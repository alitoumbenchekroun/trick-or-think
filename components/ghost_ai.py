# ─────────────────────────────────────────────
#  ghost_ai.py  --  the AI ghost companion
#  Uses OpenAI if key is set, falls back to
#  smart built-in responses otherwise.
#
#  All fallback strings use plain ASCII only
#  so pygame fonts never show empty squares.
# ─────────────────────────────────────────────
import os
import random
from .settings import POINTS_HINT

try:
    from openai import OpenAI
    _OPENAI_AVAILABLE = True
except ImportError:
    _OPENAI_AVAILABLE = False


# ── Fallback lines (pure ASCII) ───────────────
_INTRO_LINES = [
    "Boooo!  I'm Specto, your ghostly guide. I'll haunt... I mean *help* you!",
    "Mwahahaha! Don't worry, I only scare wrong answers. Let's go!",
    "Welcome to Trick or Think! Knock on a house to start a challenge!",
    "Specto at your service! Let's collect some knowledge-candy tonight!",
]

_ENCOURAGE_LINES = [
    "Here's a candy! You earned it!",
    "Sweet answer! Take a treat!",
    "Brilliant thinking -- enjoy your candy!",
    "You're a genius! Here's a candy!",
    "Fantastic! Catch this treat!",
    "Correct! The haunted house has a treat for you!",
]

_CONSOLE_LINES = [
    "Nooo! Not quite -- try again, you've got this!",
    "Almost! Give it another try -- I believe in you!",
    "Oopsie! Keep going, you'll get it!",
    "Not yet, little thinker! Try once more!",
]

_HINT_TEMPLATES = [
    "Hint: {explanation}",
    "Let me whisper a secret... {explanation}",
    "My crystal ball says: {explanation}",
    "Here's a spooky clue: {explanation}",
]

_WORLD_GREET = {
    "algebra":     "Welcome to the Matrix Dimension! Numbers here have POWER... and so do you!",
    "geometry":    "Beware the Blueprint Realm! Every angle hides a secret!",
    "logic":       "The Circuit Board World crackles with logic! Think carefully!",
    "probability": "Welcome to the Ghost Casino! Fortune favours the mathematically brave!",
    "python":      "You've entered the Dark Terminal! The code never sleeps... and neither do I!",
    "binary":      "The Bit Dimension awaits! Everything here is 0 or 1 -- including your fate!",
}

_TREAT_LINES = [
    "TREAT!  Fantastic work, little scholar!",
    "TREAT!  The spirits are pleased!",
    "TREAT!  You outsmarted the haunted house!",
    "TREAT!  Specto approves of your brilliance!",
]

_TRICK_LINES = [
    "TRICK!  The ghost takes your candy...",
    "TRICK!  The spiders are laughing at you!",
    "TRICK!  Even skeletons got that one right!",
    "TRICK!  Try again -- ghosts never give up!",
]


def random_correct_reaction() -> str:
    return random.choice(_ENCOURAGE_LINES)


def random_wrong_reaction() -> str:
    return random.choice(_CONSOLE_LINES)


class GhostAI:
    def __init__(self):
        self.client      = None
        self.use_openai  = False
        self.history     = []
        self._setup_openai()

    def _setup_openai(self):
        if not _OPENAI_AVAILABLE:
            return
        key = os.getenv("OPENAI_API_KEY", "")
        if key and key != "your_openai_api_key_here":
            try:
                self.client     = OpenAI(api_key=key)
                self.use_openai = True
            except Exception:
                self.use_openai = False

    # ── Public API ───────────────────────────
    def greet(self):
        if self.use_openai:
            return self._ask(
                "You are Specto, a friendly ghost tutor in a Halloween game. "
                "Greet the player in one short sentence (max 20 words, NO emoji). "
                "Be playful and Halloween-themed."
            )
        return random.choice(_INTRO_LINES)

    def world_greet(self, subject_id: str, subject_label: str) -> str:
        if self.use_openai:
            return self._ask(
                f"The player entered the {subject_label} world in a Halloween game. "
                f"Welcome them with ONE spooky sentence (max 18 words, NO emoji) "
                f"tying Halloween to {subject_label}."
            )
        return _WORLD_GREET.get(
            subject_id,
            f"Welcome to the {subject_label} world! Solve all three sub-challenges!"
        )

    def on_correct(self, subject: str, question_text: str):
        if self.use_openai:
            return self._ask(
                f"The player answered a {subject} question correctly. "
                "Say 'You're a genius!' and add a short Halloween-themed celebration "
                "(max 15 words, NO emoji)."
            )
        return random_correct_reaction()

    def on_wrong(self, subject: str, question_text: str):
        if self.use_openai:
            return self._ask(
                f"The player answered a {subject} question incorrectly. "
                "Do not reveal or explain the answer and do not give a hint. "
                "Say 'Nooo! Not quite -- try again, you've got this!' or similar "
                "(max 15 words, NO emoji)."
            )
        return random_wrong_reaction()

    def give_hint(self, question: dict, score_ref: list) -> tuple[str, int]:
        explanation = question.get("explanation", "Think carefully about the problem.")
        course_note = question.get("course_note", "")
        difficulty = str(question.get("difficulty", "")).lower()
        if difficulty in ("intermediate", "advanced"):
            course = question.get("course") or {}
            explanation = course.get("theory") or (
                "Identify the relevant rule, then apply it to the given information."
            )
        if self.use_openai:
            hint = self._ask(
                f"Question: {question['text']}\n"
                f"Course concept: {course_note}\n"
                f"Method hint: {explanation}\n"
                "Give a subtle methodological nudge (1-2 sentences, NO emoji, do NOT give the final number or option)."
            )
        else:
            hint = random.choice(_HINT_TEMPLATES).format(explanation=explanation)
        score_ref[0] = POINTS_HINT
        return hint, POINTS_HINT
        
    def trick_or_treat_call(self, correct: bool) -> str:
        if correct:
            if self.use_openai:
                return self._ask(
                    "Announce 'TREAT!' dramatically in one sentence (max 12 words, NO emoji)."
                )
            return random.choice(_TREAT_LINES)
        else:
            if self.use_openai:
                return self._ask(
                    "Announce 'TRICK!' dramatically in one spooky sentence (max 12 words, NO emoji)."
                )
            return random.choice(_TRICK_LINES)

    def _ask(self, prompt: str) -> str:
        self.history.append({"role": "user", "content": prompt})
        try:
            resp = self.client.chat.completions.create(
                model    = "gpt-3.5-turbo",
                messages = [
                    {"role": "system",
                     "content": (
                         "You are Specto, a friendly ghost inside a Halloween educational "
                         "game. Keep responses SHORT (1-2 sentences), fun, spooky, and "
                         "educational. Never use emoji -- plain ASCII only."
                     )}
                ] + self.history[-6:],
                max_tokens  = 80,
                temperature = 0.8,
            )
            answer = resp.choices[0].message.content.strip()
            self.history.append({"role": "assistant", "content": answer})
            return answer
        except Exception as e:
            return f"(Specto is temporarily spooked: {e})"
