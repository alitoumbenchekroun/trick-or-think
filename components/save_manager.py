"""JSON-backed persistence for Trick or Think player progress."""

from __future__ import annotations

import copy
import json
import os
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


COSMETIC_CATALOG: dict[str, dict[str, Any]] = {
    "top_hat": {"category": "hat", "price": 0},
    "wizard_hat": {"category": "hat", "price": 100},
    "pumpkin_crown": {"category": "hat", "price": 150},
    "math_halo": {"category": "hat", "price": 200},
    "default_cape": {"category": "cape", "price": 0},
    "patchwork_dress": {"category": "cape", "price": 125},
    "starlight_trail": {"category": "trail", "price": 175},
    "binary_trail": {"category": "trail", "price": 250},
}

_SCHEMA_VERSION = 1
_CATEGORIES = ("hat", "cape", "trail")
_LEGACY_COSMETIC_IDS = {"vampire_cape": "patchwork_dress"}
_FREE_COSMETICS = ("top_hat", "default_cape")
_MAX_TIME_ATTACK_RECORDS = 5
_REPLACE_ATTEMPTS = 5
_REPLACE_RETRY_DELAY_SECONDS = 0.05


class SaveWriteError(Exception):
    """Raised when updated save data cannot be written to disk."""


def _default_data() -> dict[str, Any]:
    return {
        "schema_version": _SCHEMA_VERSION,
        "total_candies": 0,
        "cosmetics": {
            "unlocked": list(_FREE_COSMETICS),
            "equipped": {
                "hat": "top_hat",
                "cape": "default_cape",
                "trail": None,
            },
        },
        "achievements": [],
        "grimoire_topics": [],
        "time_attack_scores": [],
        "adventure_progress": {
            "score": 0,
            "topic_progress": {},
            "rewarded_question_keys": [],
        },
    }


def _clean_identifier(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a non-empty string")
    return value.strip()


def _nonnegative_integer(value: Any) -> int | None:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        return None
    return value


def _normalize_topic_progress(raw_topics: Any, strict: bool = False) -> dict[str, dict[str, Any]]:
    if not isinstance(raw_topics, dict):
        if strict:
            raise TypeError("topic_progress must be a dictionary")
        return {}

    normalized: dict[str, dict[str, Any]] = {}
    integer_fields = (
        "q_index", "questions_completed", "wrong_answers",
        "question_position", "last_question_first_index",
    )
    list_fields = ("question_sequence", "last_question_indices")

    for topic_id, raw_state in raw_topics.items():
        if not isinstance(topic_id, str) or not topic_id.strip() or not isinstance(raw_state, dict):
            if strict:
                raise ValueError("topic_progress entries must have a topic name and dictionary value")
            continue

        state: dict[str, Any] = {}
        for field in integer_fields:
            if field not in raw_state:
                continue
            value = _nonnegative_integer(raw_state[field])
            if value is None:
                if strict:
                    raise ValueError(f"{field} must be a nonnegative integer")
                continue
            state[field] = value

        visited = raw_state.get("visited", False)
        if not isinstance(visited, bool):
            if strict:
                raise ValueError("visited must be a boolean")
            visited = False
        state["visited"] = visited

        for field in list_fields:
            if field not in raw_state:
                continue
            raw_indices = raw_state[field]
            indices = (
                [_nonnegative_integer(index) for index in raw_indices]
                if isinstance(raw_indices, list)
                else None
            )
            if indices is None or any(index is None for index in indices):
                if strict:
                    raise ValueError(f"{field} must be a list of nonnegative integers")
                continue
            state[field] = indices

        difficulty = raw_state.get("session_difficulty")
        if isinstance(difficulty, str) and difficulty.strip():
            state["session_difficulty"] = difficulty.strip()
        elif difficulty is not None and strict:
            raise ValueError("session_difficulty must be a non-empty string")

        normalized[topic_id.strip()] = state

    return normalized


def _normalize_rewarded_question_keys(
    raw_keys: Any, strict: bool = False
) -> list[tuple[str, str, int]]:
    if not isinstance(raw_keys, list):
        if strict:
            raise TypeError("rewarded_question_keys must be a list")
        return []

    normalized = set()
    for raw_key in raw_keys:
        if not isinstance(raw_key, (list, tuple)) or len(raw_key) != 3:
            if strict:
                raise ValueError("rewarded question keys must contain topic, difficulty, and index")
            continue
        topic, difficulty, index = raw_key
        clean_index = _nonnegative_integer(index)
        if (
            not isinstance(topic, str) or not topic.strip()
            or not isinstance(difficulty, str) or not difficulty.strip()
            or clean_index is None
        ):
            if strict:
                raise ValueError("rewarded question key values are invalid")
            continue
        normalized.add((topic.strip(), difficulty.strip(), clean_index))

    return sorted(normalized)


def _timestamp(value: str | datetime | None = None) -> str:
    if value is None:
        moment = datetime.now(timezone.utc)
    elif isinstance(value, datetime):
        moment = value
    elif isinstance(value, str):
        try:
            moment = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
        except ValueError as exc:
            raise ValueError("recorded_at must be a valid ISO 8601 timestamp") from exc
    else:
        raise TypeError("recorded_at must be a datetime, ISO 8601 string, or None")

    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=timezone.utc)
    return moment.astimezone(timezone.utc).isoformat(timespec="seconds")


class SaveManager:
    """Load, validate, and atomically persist player progress as JSON."""

    def __init__(self, path: str | os.PathLike[str] | None = None) -> None:
        project_root = Path(__file__).resolve().parent.parent
        self.path = Path(path) if path is not None else project_root / "save_data.json"
        self._data = self._load()

    def _load(self) -> dict[str, Any]:
        try:
            with self.path.open("r", encoding="utf-8") as save_file:
                raw_data = json.load(save_file)
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            return _default_data()

        if not isinstance(raw_data, dict):
            return _default_data()
        version = raw_data.get("schema_version", _SCHEMA_VERSION)
        if type(version) is not int or version != _SCHEMA_VERSION:
            return _default_data()

        data = _default_data()
        candies = _nonnegative_integer(raw_data.get("total_candies"))
        if candies is not None:
            data["total_candies"] = candies

        raw_cosmetics = raw_data.get("cosmetics")
        if isinstance(raw_cosmetics, dict):
            raw_unlocked = raw_cosmetics.get("unlocked")
            unlocked: list[str] = list(_FREE_COSMETICS)
            if isinstance(raw_unlocked, list):
                for cosmetic_id in raw_unlocked:
                    if (
                        isinstance(cosmetic_id, str)
                    ):
                        cosmetic_id = _LEGACY_COSMETIC_IDS.get(
                            cosmetic_id, cosmetic_id
                        )
                        if (
                            cosmetic_id in COSMETIC_CATALOG
                            and cosmetic_id not in unlocked
                        ):
                            unlocked.append(cosmetic_id)
            data["cosmetics"]["unlocked"] = unlocked

            raw_equipped = raw_cosmetics.get("equipped")
            if isinstance(raw_equipped, dict):
                for category in _CATEGORIES:
                    cosmetic_id = raw_equipped.get(category)
                    if isinstance(cosmetic_id, str):
                        cosmetic_id = _LEGACY_COSMETIC_IDS.get(
                            cosmetic_id, cosmetic_id
                        )
                    if (
                        isinstance(cosmetic_id, str)
                        and cosmetic_id in data["cosmetics"]["unlocked"]
                        and COSMETIC_CATALOG[cosmetic_id]["category"] == category
                    ):
                        data["cosmetics"]["equipped"][category] = cosmetic_id

        for key in ("achievements", "grimoire_topics"):
            raw_values = raw_data.get(key)
            if isinstance(raw_values, list):
                values: list[str] = []
                for value in raw_values:
                    if isinstance(value, str) and value.strip() and value.strip() not in values:
                        values.append(value.strip())
                data[key] = values

        raw_scores = raw_data.get("time_attack_scores")
        if isinstance(raw_scores, list):
            scores: list[dict[str, Any]] = []
            for record in raw_scores:
                if isinstance(record, dict):
                    score = _nonnegative_integer(record.get("score"))
                    recorded_at = record.get("recorded_at")
                else:
                    score = _nonnegative_integer(record)
                    recorded_at = None
                if score is None:
                    continue
                if isinstance(recorded_at, str):
                    try:
                        recorded_at = _timestamp(recorded_at)
                    except ValueError:
                        recorded_at = None
                else:
                    recorded_at = None
                scores.append({"score": score, "recorded_at": recorded_at})
            data["time_attack_scores"] = sorted(
                scores, key=lambda item: item["score"], reverse=True
            )[:_MAX_TIME_ATTACK_RECORDS]

        raw_adventure = raw_data.get("adventure_progress")
        if isinstance(raw_adventure, dict):
            score = _nonnegative_integer(raw_adventure.get("score"))
            if score is not None:
                data["adventure_progress"]["score"] = score
            data["adventure_progress"]["topic_progress"] = _normalize_topic_progress(
                raw_adventure.get("topic_progress")
            )
            data["adventure_progress"]["rewarded_question_keys"] = (
                _normalize_rewarded_question_keys(
                    raw_adventure.get("rewarded_question_keys")
                )
            )
        return data

    def _write(self, data: dict[str, Any]) -> None:
        temporary_path: Path | None = None
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=self.path.parent,
                prefix=f".{self.path.name}.",
                suffix=".tmp",
                delete=False,
            ) as save_file:
                temporary_path = Path(save_file.name)
                json.dump(data, save_file, ensure_ascii=False, indent=2, sort_keys=True)
                save_file.write("\n")
                save_file.flush()
                os.fsync(save_file.fileno())
            for attempt in range(_REPLACE_ATTEMPTS):
                try:
                    os.replace(temporary_path, self.path)
                    temporary_path = None
                    break
                except PermissionError:
                    if attempt + 1 == _REPLACE_ATTEMPTS:
                        raise
                    time.sleep(_REPLACE_RETRY_DELAY_SECONDS * (2 ** attempt))
        except (OSError, TypeError, ValueError) as exc:
            raise SaveWriteError(f"Could not write save file at {self.path}") from exc
        finally:
            if temporary_path is not None:
                try:
                    temporary_path.unlink()
                except OSError:
                    pass

    def _commit(self, data: dict[str, Any]) -> None:
        self._write(data)
        self._data = data

    @staticmethod
    def _amount(amount: int) -> int:
        if isinstance(amount, bool) or not isinstance(amount, int):
            raise TypeError("amount must be an integer")
        if amount < 0:
            raise ValueError("amount cannot be negative")
        return amount

    def save(self) -> None:
        """Write the current state to disk, raising SaveWriteError on failure."""
        self._write(self._data)

    def get_balance(self) -> int:
        """Return the current candy balance."""
        return self._data["total_candies"]

    def get_adventure_progress(self) -> dict[str, Any]:
        """Return the saved Adventure score and per-topic progress."""
        return copy.deepcopy(self._data["adventure_progress"])

    def save_adventure_progress(
        self,
        score: int,
        topic_progress: dict[str, dict[str, Any]],
        rewarded_question_keys: set[tuple[str, str, int]] | None = None,
    ) -> None:
        """Persist Adventure score, topic progress, and rewarded questions."""
        score = self._amount(score)
        normalized_progress = _normalize_topic_progress(topic_progress, strict=True)
        raw_keys = (
            self._data["adventure_progress"]["rewarded_question_keys"]
            if rewarded_question_keys is None
            else list(rewarded_question_keys)
        )
        normalized_keys = _normalize_rewarded_question_keys(raw_keys, strict=True)
        data = copy.deepcopy(self._data)
        data["adventure_progress"] = {
            "score": score,
            "topic_progress": normalized_progress,
            "rewarded_question_keys": normalized_keys,
        }
        self._commit(data)

    def award_candies(self, amount: int) -> int:
        """Add candies and return the new balance."""
        amount = self._amount(amount)
        if amount:
            data = copy.deepcopy(self._data)
            data["total_candies"] += amount
            self._commit(data)
        return self.get_balance()

    def spend_candies(self, amount: int) -> bool:
        """Spend candies if affordable; return whether the spend succeeded."""
        amount = self._amount(amount)
        if amount > self.get_balance():
            return False
        if amount:
            data = copy.deepcopy(self._data)
            data["total_candies"] -= amount
            self._commit(data)
        return True

    def unlock_cosmetic(self, cosmetic_id: str) -> bool:
        """Unlock a catalog cosmetic, charging its price when applicable."""
        cosmetic_id = _clean_identifier(cosmetic_id, "cosmetic_id")
        if cosmetic_id not in COSMETIC_CATALOG:
            raise ValueError(f"Unknown cosmetic: {cosmetic_id}")
        unlocked = self._data["cosmetics"]["unlocked"]
        if cosmetic_id in unlocked:
            return False
        price = COSMETIC_CATALOG[cosmetic_id]["price"]
        if self.get_balance() < price:
            return False

        data = copy.deepcopy(self._data)
        data["total_candies"] -= price
        data["cosmetics"]["unlocked"].append(cosmetic_id)
        self._commit(data)
        return True

    def equip_cosmetic(self, cosmetic_id: str) -> bool:
        """Equip an unlocked cosmetic; return False if it is still locked."""
        cosmetic_id = _clean_identifier(cosmetic_id, "cosmetic_id")
        if cosmetic_id not in COSMETIC_CATALOG:
            raise ValueError(f"Unknown cosmetic: {cosmetic_id}")
        if cosmetic_id not in self._data["cosmetics"]["unlocked"]:
            return False

        category = COSMETIC_CATALOG[cosmetic_id]["category"]
        if self._data["cosmetics"]["equipped"][category] != cosmetic_id:
            data = copy.deepcopy(self._data)
            data["cosmetics"]["equipped"][category] = cosmetic_id
            self._commit(data)
        return True

    def unlock_achievement(self, achievement_id: str) -> bool:
        """Record a newly earned achievement; return False if already earned."""
        achievement_id = _clean_identifier(achievement_id, "achievement_id")
        if achievement_id in self._data["achievements"]:
            return False
        data = copy.deepcopy(self._data)
        data["achievements"].append(achievement_id)
        self._commit(data)
        return True

    def unlock_topic(self, topic_id: str) -> bool:
        """Record a newly unlocked grimoire topic."""
        topic_id = _clean_identifier(topic_id, "topic_id")
        if topic_id in self._data["grimoire_topics"]:
            return False
        data = copy.deepcopy(self._data)
        data["grimoire_topics"].append(topic_id)
        self._commit(data)
        return True

    def record_time_attack_score(
        self, score: int, recorded_at: str | datetime | None = None
    ) -> bool:
        """Save a score if it belongs in the top five; return whether it placed."""
        score = self._amount(score)
        timestamp = _timestamp(recorded_at)
        existing = self._data["time_attack_scores"]
        if (
            len(existing) >= _MAX_TIME_ATTACK_RECORDS
            and score < existing[-1]["score"]
        ):
            return False

        data = copy.deepcopy(self._data)
        records = data["time_attack_scores"]
        records.append({"score": score, "recorded_at": timestamp})
        records.sort(key=lambda item: item["score"], reverse=True)
        data["time_attack_scores"] = records[:_MAX_TIME_ATTACK_RECORDS]
        self._commit(data)
        return True

    def get_unlocked_cosmetics(self, category: str | None = None) -> list[str]:
        """Return unlocked cosmetic IDs, optionally filtered by category."""
        if category is not None and category not in _CATEGORIES:
            raise ValueError(f"Unknown cosmetic category: {category}")
        unlocked = self._data["cosmetics"]["unlocked"]
        if category is None:
            return list(unlocked)
        return [
            cosmetic_id
            for cosmetic_id in unlocked
            if COSMETIC_CATALOG[cosmetic_id]["category"] == category
        ]

    def get_equipped_cosmetic(self, category: str) -> str | None:
        """Return the equipped cosmetic ID for a category."""
        if category not in _CATEGORIES:
            raise ValueError(f"Unknown cosmetic category: {category}")
        return self._data["cosmetics"]["equipped"][category]

    def get_unlocked_achievements(self) -> list[str]:
        """Return earned achievement IDs."""
        return list(self._data["achievements"])

    def get_unlocked_topics(self) -> list[str]:
        """Return unlocked grimoire topic IDs."""
        return list(self._data["grimoire_topics"])

    def get_time_attack_scores(self) -> list[dict[str, Any]]:
        """Return a copy of the top-five Time Attack score records."""
        return copy.deepcopy(self._data["time_attack_scores"])

    def get_data(self) -> dict[str, Any]:
        """Return a defensive copy of the complete normalized save document."""
        return copy.deepcopy(self._data)


__all__ = ["COSMETIC_CATALOG", "SaveManager", "SaveWriteError"]
