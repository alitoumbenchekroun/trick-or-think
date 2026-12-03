# ─────────────────────────────────────────────
#  ghost_entity.py  –  the ghost's on-screen
#  movement (follows the player)
# ─────────────────────────────────────────────
import pygame
import math
import random
from .settings import *

# ── Idle taunts (player hasn't moved for a while) ──
_IDLE_LINES = [
    "Come on, knock on a door! Are you scared?",
    "The houses won't haunt themselves... move it!",
    "I didn't follow you all night to watch you stand there!",
    "Tick-tock... the candy won't collect itself!",
    "Psst -- that house over there is VERY suspicious. Just saying.",
    "You look like you're thinking. That's the right spirit! Now GO!",
    "I can wait forever. I'm a ghost. Can YOU?",
    "Even the pumpkins are laughing at you right now.",
]

# ── Escape taunts (player runs far from all houses) ──
_ESCAPE_LINES = [
    "Where do you think you're going?! I'm RIGHT HERE.",
    "You can't outrun a ghost! Spoiler: I float.",
    "Running away? That's a TRICK, not a treat!",
    "Oh, so we're doing cardio now? IN A HAUNTED STREET?",
    "Come baaack! The maths won't solve itself!",
    "I see you over there. Yes, YOU.",
    "Every step away from a house costs you candy. Turn around!",
]

# ── Wrong-door replies (main street only) ──
_MISSED_HOUSE_LINES = [
    "Wrong door, kiddo. My haunted-house radar says try another!",
    "That's not a house, that's a very committed wall.",
    "Knock-knock! ...Nope, this one's just scenery.",
    "The ghost concierge says: please choose a haunted address.",
]

_WANDER_LINES = [
    "You've done enough laps, kid. Pick a spooky door!",
    "I'm a ghost and even I think you're running a little too much!",
    "Speed-run the houses, not the sidewalk!",
    "The houses aren't playing hide-and-seek. Go knock!",
]

_LOCKED_DOOR_LINES = (
    "That door is locked! Solve the previous challenge first.",
    "You'll need the last house's answer before this one opens.",
    "Not yet! Go back and answer the previous question first.",
)

_ANGRY_LOCKED_DOOR_LINES = (
    "Grr! I said answer the previous question first!",
    "Stop rattling that door and finish the last challenge!",
    "I'm getting angry! Go solve the previous house!",
    "Quit trying this lock! The earlier house still needs an answer!",
    "That's enough! Answer the last question, then come back!",
)


class GhostEntity:
    _GHOST_WIDTH = 44
    _GHOST_HEIGHT = 46
    _INTERCEPT_GAP = 8
    _INTERCEPT_SPEED_MULTIPLIER = 3.5

    # How long (ms) the player must be still before ghost complains
    _IDLE_THRESHOLD  = 5_000
    # How long (ms) to wander near houses before the ghost nudges the player
    _HOUSE_LOITER_THRESHOLD = 5_000
    _HOUSE_LOITER_DIST = 180
    # How long (ms) of continuous movement before the ghost comments
    _WANDER_THRESHOLD = 6_000
    # How far from the nearest house (px) triggers escape taunts
    _ESCAPE_DIST     = 350
    # Minimum gap (ms) between any two spontaneous ghost lines
    _TAUNT_COOLDOWN  = 8_000

    def __init__(self, x: int, y: int):
        self.x        = float(x)
        self.world_w  = SCREEN_W      # horizontal extent the ghost may roam
        self.y        = float(y)
        self.frame    = 0
        self.speaking = False
        self.happy    = False

        self._speech_text  = ""
        self._speech_timer = 0      # ms remaining
        self._intercept_target = None
        self._intercept_message = ""
        self._locked_door_attempts = 0
        self.anger_level = 0

        # Idle / escape tracking
        self._last_player_x   = x
        self._last_player_y   = y
        self._idle_ms         = 0
        self._house_loiter_ms = 0
        self._moving_ms       = 0
        self._taunt_cooldown  = 3_000   # start with a small delay so greeting lands first

    # ── Follow the player ────────────────────
    def update(self, player_x: float, player_y: float, dt: int,
               house_positions: list | None = None):
        self.frame += 1

        # ── Speech timer ──────────────────────
        if self._speech_timer > 0:
            self._speech_timer -= dt
            if self._speech_timer <= 0:
                self.speaking     = False
                self._speech_text = ""
                self.happy        = False

        # ── Chase logic ───────────────────────
        if self._intercept_target is not None:
            target_x, target_y = self._intercept_target
            dx = target_x - self.x
            dy = target_y - self.y
            dist = math.hypot(dx, dy)
            step = GHOST_SPEED * self._INTERCEPT_SPEED_MULTIPLIER
            if dist <= step:
                self.x, self.y = target_x, target_y
                self._intercept_target = None
                message = self._intercept_message
                self._intercept_message = ""
                self.say(message)
            else:
                self.x += (dx / dist) * step
                self.y += (dy / dist) * step
        else:
            dx = player_x - self.x
            dy = player_y - self.y
            dist = math.hypot(dx, dy)

            if dist > GHOST_FOLLOW_DIST:
                speed = GHOST_SPEED * min(2.0, dist / GHOST_FOLLOW_DIST)
                self.x += (dx / dist) * speed
                self.y += (dy / dist) * speed

        self.x = max(0, min(self.world_w - 48, self.x))
        self.y = max(44, min(SCREEN_H - 80, self.y))

        # ── Idle / escape detection ───────────
        previous_x = self._last_player_x
        previous_y = self._last_player_y
        moved = math.hypot(player_x - previous_x,
                           player_y - previous_y) > 3
        self._last_player_x = player_x
        self._last_player_y = player_y

        if moved:
            self._idle_ms = 0
            self._moving_ms += dt
        else:
            self._idle_ms += dt
            self._moving_ms = 0

        nearest = None
        previous_nearest = None
        if house_positions:
            nearest = min(
                math.hypot(player_x - hx, player_y - hy)
                for hx, hy in house_positions
            )
            if moved:
                previous_nearest = min(
                    math.hypot(previous_x - hx, previous_y - hy)
                    for hx, hy in house_positions
                )
            if moved and nearest <= self._HOUSE_LOITER_DIST:
                self._house_loiter_ms += dt
            else:
                self._house_loiter_ms = 0
        else:
            self._house_loiter_ms = 0

        if self._taunt_cooldown > 0:
            self._taunt_cooldown -= dt
            return          # don't fire a taunt yet

        # Already speaking? don't interrupt
        if self.speaking:
            return

        # Idle taunt
        if (self._idle_ms >= self._IDLE_THRESHOLD
                or self._house_loiter_ms >= self._HOUSE_LOITER_THRESHOLD):
            self.say(random.choice(_IDLE_LINES))
            self._taunt_cooldown = self._TAUNT_COOLDOWN
            self._idle_ms        = 0
            self._house_loiter_ms = 0
            self._moving_ms = 0
            return

        # Escape taunt — only when house_positions are provided
        if (nearest is not None and previous_nearest is not None
                and nearest > self._ESCAPE_DIST and nearest > previous_nearest):
            self.say(random.choice(_ESCAPE_LINES))
            self._taunt_cooldown = self._TAUNT_COOLDOWN
            self._moving_ms = 0
            return

        if self._moving_ms >= self._WANDER_THRESHOLD:
            self.say(random.choice(_WANDER_LINES))
            self._taunt_cooldown = self._TAUNT_COOLDOWN
            self._moving_ms = 0

    def on_missed_house(self):
        if self.speaking or self._taunt_cooldown > 0:
            return
        self.say(random.choice(_MISSED_HOUSE_LINES))
        self._taunt_cooldown = self._TAUNT_COOLDOWN
        self._idle_ms = 0
        self._house_loiter_ms = 0
        self._moving_ms = 0

    def intercept(self, x: float, y: float):
        self._locked_door_attempts += 1
        attempts = self._locked_door_attempts
        if attempts <= len(_LOCKED_DOOR_LINES):
            message = _LOCKED_DOOR_LINES[attempts - 1]
        else:
            angry_index = attempts - len(_LOCKED_DOOR_LINES) - 1
            message = _ANGRY_LOCKED_DOOR_LINES[angry_index % len(_ANGRY_LOCKED_DOOR_LINES)]
        self.anger_level = min(3, max(0, attempts - len(_LOCKED_DOOR_LINES)))

        player_x = max(0, min(SCREEN_W - PLAYER_SIZE, x))
        player_y = max(0, min(SCREEN_H - PLAYER_SIZE, y))
        left_x = player_x - self._GHOST_WIDTH - self._INTERCEPT_GAP
        right_x = player_x + PLAYER_SIZE + self._INTERCEPT_GAP
        max_ghost_x = SCREEN_W - 48
        left_available = left_x >= 0
        right_available = right_x <= max_ghost_x
        ghost_left_of_player = (
            self.x + self._GHOST_WIDTH / 2 < player_x + PLAYER_SIZE / 2
        )

        if (ghost_left_of_player and left_available) or not right_available:
            target_x = left_x
        else:
            target_x = right_x
        target_x = max(0, min(max_ghost_x, target_x))
        target_y = player_y + (PLAYER_SIZE - self._GHOST_HEIGHT) / 2
        target_y = max(44, min(SCREEN_H - 80, target_y))
        self._intercept_target = (target_x, target_y)
        self._intercept_message = message
        self.speaking = False
        self._speech_text = ""
        self._speech_timer = 0

    def calm_down(self):
        self._locked_door_attempts = 0
        self.anger_level = 0
        self._intercept_target = None
        self._intercept_message = ""

    # ── Speech ───────────────────────────────
    def say(self, text: str, duration_ms: int = GHOST_SPEECH_TIMEOUT, happy: bool = False):
        self._speech_text  = text
        self._speech_timer = duration_ms
        self.speaking      = True
        self.happy         = happy

    def clear_speech(self):
        self._speech_text = ""
        self._speech_timer = 0
        self.speaking = False
        self.happy = False

    @property
    def speech_text(self) -> str:
        return self._speech_text if self.speaking else ""
