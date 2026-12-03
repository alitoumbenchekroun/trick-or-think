import json
import queue
import threading
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from components.save_manager import SaveManager
from components.settings import SUBJECTS
import main as game_module
from main import TrickOrThink


class AdventureProgressTests(unittest.TestCase):
    @staticmethod
    def _house_slots():
        return [
            {
                "rect": None,
                "hover_rect": None,
                "door_rect": None,
                "door_cx": 0,
                "stand_pos": (0, 0),
                "x": 0,
                "y": 0,
            }
            for _ in SUBJECTS
        ]

    def test_adventure_score_and_topic_progress_survive_reload(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "save.json"
            save_manager = SaveManager(path)
            topic_progress = {
                "arith_primes": {
                    "q_index": 3,
                    "visited": True,
                    "questions_completed": 1,
                    "wrong_answers": 2,
                    "question_sequence": [3, 5, 7],
                    "question_position": 1,
                    "session_difficulty": "Intermediate",
                    "last_question_indices": [3, 5, 7],
                    "last_question_first_index": 3,
                }
            }

            save_manager.award_candies(35)
            rewarded_keys = {("arith_primes", "Intermediate", 3)}
            save_manager.save_adventure_progress(80, topic_progress, rewarded_keys)
            reloaded = SaveManager(path)

            self.assertEqual(reloaded.get_balance(), 35)
            self.assertEqual(
                reloaded.get_adventure_progress(),
                {
                    "score": 80,
                    "topic_progress": topic_progress,
                    "rewarded_question_keys": list(rewarded_keys),
                },
            )

    def test_existing_save_without_adventure_data_keeps_candies(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "save.json"
            path.write_text(
                json.dumps({"schema_version": 1, "total_candies": 52}),
                encoding="utf-8",
            )

            save_manager = SaveManager(path)

            self.assertEqual(save_manager.get_balance(), 52)
            self.assertEqual(
                save_manager.get_adventure_progress(),
                {
                    "score": 0,
                    "topic_progress": {},
                    "rewarded_question_keys": [],
                },
            )

    def test_build_houses_restores_completed_subjects_from_topic_progress(self):
        completed_subject = SUBJECTS[0]
        topic_progress = {
            sub["topic"]: {"visited": True}
            for sub in completed_subject["sub_houses"]
        }
        game = TrickOrThink.__new__(TrickOrThink)
        game.street = SimpleNamespace(slots=self._house_slots())
        game.topic_progress = topic_progress

        game._build_houses()

        visited = {
            house["subject"]["id"]
            for house in game.houses
            if house["visited"]
        }
        self.assertEqual(visited, {completed_subject["id"]})

    def test_start_game_restores_saved_score_and_house_progress(self):
        with tempfile.TemporaryDirectory() as directory:
            save_manager = SaveManager(Path(directory) / "save.json")
            completed_subject = SUBJECTS[0]
            topic_progress = {
                sub["topic"]: {
                    "q_index": 1,
                    "visited": True,
                    "questions_completed": 1,
                    "wrong_answers": 0,
                    "question_sequence": [0, 1, 2],
                    "question_position": 1,
                    "session_difficulty": "Intermediate",
                }
                for sub in completed_subject["sub_houses"]
            }
            save_manager.save_adventure_progress(80, topic_progress)

            class FakeGhost:
                def __init__(self, x, y):
                    self.x = x
                    self.world_w = 0
                    self.y = y

            class FakeThread:
                def __init__(self, target, daemon=None):
                    self.target = target
                    self.daemon = daemon

                def start(self):
                    pass

            game = TrickOrThink.__new__(TrickOrThink)
            game.save_manager = save_manager
            game.progression = SimpleNamespace(reset_run=lambda: None)
            game.potions = SimpleNamespace(reset_run=lambda: None)
            game.menu_screen = SimpleNamespace(avatar_choice="boy")
            game._rewarded_question_keys = set()
            game._score_lock = threading.Lock()
            game._pending_score_deltas = []
            game._active_score_animation = None
            game._score_animation_requests = queue.Queue()
            game.street = SimpleNamespace(slots=self._house_slots())
            game.camera = SimpleNamespace(snap=lambda _: None)
            game.sfx = SimpleNamespace(start_music=lambda: None)
            game.popups = []

            with (
                patch.object(game_module, "GhostEntity", FakeGhost),
                patch.object(game_module, "GhostAI", lambda: SimpleNamespace(greet=lambda: "")),
                patch.object(game_module.threading, "Thread", FakeThread),
            ):
                game._start_game("Intermediate")

            self.assertEqual(game.player.score, 80)
            self.assertEqual(game.player.level, 2)
            self.assertEqual(game._scoreboard_value, 80)
            self.assertEqual(game._question_progress_counts(), (3, 129))
            self.assertEqual(
                {
                    house["subject"]["id"]
                    for house in game.houses
                    if house["visited"]
                },
                {completed_subject["id"]},
            )


if __name__ == "__main__":
    unittest.main()
