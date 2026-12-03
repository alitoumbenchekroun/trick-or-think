#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════
#  TRICK OR THINK  🎃
#  A haunted world of maths & coding  –  main entry point
# ═══════════════════════════════════════════════════════════
import os
import sys
import random
import threading
import queue
import math

import pygame
from dotenv import load_dotenv

load_dotenv()

# ── local imports ────────────────────────────────────────
from components.settings       import *
from components.renderer       import (draw_background, draw_foreground_mist, draw_house,
                                       draw_entity_shadow,
                                       draw_player, draw_ghost,
                                       draw_speech_bubble, draw_hud,
                                       draw_score_popup, draw_text,
                                       draw_proximity_house_arrow,
                                       draw_wrapped_candy,
                                       SCOREBOARD_CANDY_CENTER,
                                       SCOREBOARD_VALUE_CENTER)
from components.world_renderer import (draw_world_background,
                                       draw_sub_house,
                                       draw_fun_fact_popup,
                                       fun_fact_duration_ms,
                                       draw_world_hud_hint)
from components.player         import Player
from components import street_world as sw
from components.zombies        import ZombieManager
from components.ghost_entity   import GhostEntity
from components.ghost_ai       import GhostAI, random_correct_reaction, random_wrong_reaction
from components.questions      import QUESTIONS
from components.question_screen import QuestionScreen
from components.ui_screens     import (MainMenuScreen, AvatarScreen, DifficultyScreen,
                                       GameOverScreen, WinScreen)
from components.save_manager   import SaveManager
from components.progression    import (
    ProgressionSystem,
    draw_cape,
    draw_ghost_cosmetic,
)
from components.potions        import PotionSystem
from components.modes          import ModeSelectScreen, TimeAttackRun, BossBattle
from components.weather       import WeatherSystem
from components.ui_extras     import ShopScreen, TrophiesScreen, GrimoireScreen, HowToPlayScreen
from components.sound_manager  import SoundManager
from components.font_manager   import get_font, debug_info as font_debug_info


# ════════════════════════════════════════════════════════════
#  Game class
# ════════════════════════════════════════════════════════════
class TrickOrThink:
    QUESTIONS_PER_SUB_HOUSE = 3

    # ── Init ─────────────────────────────────────────────
    def __init__(self):

        self.current_subject  = None   
        self.sub_houses       = []    
        self.active_sub_house = None  
        self.topic_progress   = {}    
        os.environ["SDL_VIDEO_CENTERED"] = "1"
        pygame.init()
        pygame.display.set_caption(TITLE)

        self._load_fonts()

        self.sfx = SoundManager()
        self.sfx.play_intro()   # intro.mp3 dans le menu principal

        # States include the menu, mode selection, study/shop screens, and worlds.
        self.state = "menu"
        self._scene_transition_alpha = 0

        self.save_manager = SaveManager()
        self.progression = ProgressionSystem(self.save_manager)
        self.potions = PotionSystem()
        self.weather = WeatherSystem()
        self.game_mode = "adventure"
        self.time_attack = None
        self.boss_battle = None
        self._question_token = 0
        self._mode_subject = None
        self._mode_topic = ""

        self.menu_screen       = MainMenuScreen(self.f_sm, self.f_md, self.f_lg)
        self.avatar_screen     = AvatarScreen(self.f_sm, self.f_md, self.f_lg)
        self.difficulty_screen = DifficultyScreen(self.f_sm, self.f_md, self.f_lg)
        self.mode_screen       = ModeSelectScreen()
        self.extra_screens = {
            "shop": ShopScreen(self.save_manager),
            "trophies": TrophiesScreen(self.save_manager),
            "grimoire": GrimoireScreen(self.save_manager),
            "how_to_play": HowToPlayScreen(),
        }
        self.gameover_screen   = None
        self.win_screen        = None

        self.player       = None
        self.ghost_entity = None
        self.ghost_ai     = None
        self.difficulty   = "Beginner"
        self.streak       = 0
        self._topic_sources = {
            sub["topic"]: (subject, sub)
            for subject in SUBJECTS
            for sub in subject.get("sub_houses", [])
        }

        # Main street houses
        self.houses       = []
        self.active_house = None

        # Subject world (sub-houses inside a subject)
        self.current_subject  = None   # the full subject dict
        self.sub_houses       = []     # list of sub-house game objects
        self.active_sub_house = None   # sub-house being entered

        # Fun-fact popup state
        self._fun_fact_text  = ""
        self._fun_fact_timer = 0       # counts down; shown while > 0
        self._fun_fact_total  = 0       # calculated from the selected fact
        self._fun_fact_decks = {}
        self._last_fun_facts = {}

        # Question screen
        self.q_screen = None

        # Input cooldown after entering a world (prevents instant
        # re-triggering of Enter/Space that opened it)
        self._enter_cooldown = 0

        # Street (single-path world, camera, door interaction)
        self.street        = sw.StreetWorld()
        self.camera        = sw.StreetCamera()
        self.zombie_manager = ZombieManager()
        self._near_house   = None      # index of the one house whose door zone holds the player
        self._street_return = None     # player pos to restore when leaving a subject world

        # Score popups  [(text, x, y, alpha, timer)]
        self.popups   = []
        self._scoreboard_value = 0
        self._score_animation_requests = queue.Queue()
        self._score_lock = threading.Lock()
        self._pending_score_deltas = []
        self._active_score_animation = None
        self._score_pulse_timer = 0

        # Trick-or-treat announcement
        self._tot_text  = ""
        self._tot_timer = 0

        self._hint_pending = False
        self._last_click = (0, 0, -1000)
        self._rewarded_question_keys = set()
        self._current_question_reward_key = None
        self._progress_visible = False
        self._progress_ghost_message = ""
        self._progress_button_rect = pygame.Rect((SCREEN_W - 340) // 2, 6, 340, 50)
        self._progress_window_rect = pygame.Rect(28, 24, 968, 592)
        self._progress_close_rect = pygame.Rect(0, 0, 0, 0)
        self._difficulty_badge_rect = pygame.Rect(SCREEN_W - 238, 8, 216, 46)
        self._difficulty_popup_rect = pygame.Rect(SCREEN_W - 462, 62, 216, 152)
        self._difficulty_option_rects = [
            pygame.Rect(
                self._difficulty_popup_rect.x + 12,
                self._difficulty_popup_rect.y + 38 + index * 34,
                self._difficulty_popup_rect.width - 24,
                30,
            )
            for index in range(len(DIFFICULTIES))
        ]
        self._difficulty_popup_visible = False

        if sys.platform == "win32":
            try:
                import ctypes
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass

        self.win_w, self.win_h = 1366, 854
        os.environ["SDL_VIDEO_CENTERED"] = "1"
        pygame.init()
        pygame.display.set_caption(TITLE)
        self.window = pygame.display.set_mode((self.win_w, self.win_h), pygame.RESIZABLE)
        self.screen = pygame.Surface((SCREEN_W, SCREEN_H))
        self._shake_frame = pygame.Surface((SCREEN_W, SCREEN_H))
        self.clock = pygame.time.Clock()
    # ── Fonts ─────────────────────────────────────────────
    def _load_fonts(self):
        pygame.font.init()
        self.f_sm  = get_font(17)
        self.f_md  = get_font(22, bold=True)
        self.f_lg  = get_font(38, bold=True)
        print(f"[Font] {font_debug_info()}")

    # ── Start a new game ──────────────────────────────────
    def _start_game(self, difficulty: str, resume_adventure_progress: bool = True):
        self.game_mode = "adventure"
        self.time_attack = None
        self.boss_battle = None
        self.current_subject  = None
        self.sub_houses       = []
        self.active_sub_house = None
        saved_adventure = self.save_manager.get_adventure_progress()
        self.topic_progress = (
            saved_adventure["topic_progress"]
            if resume_adventure_progress
            else {}
        )
        self._rewarded_question_keys.clear()
        if resume_adventure_progress:
            self._rewarded_question_keys.update(
                saved_adventure["rewarded_question_keys"]
            )
            if not self._rewarded_question_keys:
                for topic, progress in self.topic_progress.items():
                    sequence = progress.get("question_sequence", [])
                    position = progress.get("question_position", 0)
                    difficulty = progress.get("session_difficulty")
                    if (
                        not isinstance(sequence, list)
                        or type(position) is not int
                        or not isinstance(difficulty, str)
                    ):
                        continue
                    for question_index in sequence[:min(
                        position, self.QUESTIONS_PER_SUB_HOUSE
                    )]:
                        if type(question_index) is int and question_index >= 0:
                            self._rewarded_question_keys.add(
                                (topic, difficulty, question_index)
                            )
        self._current_question_reward_key = None
        self._progress_visible = False
        self.progression.reset_run()
        self.streak = 0
        self.potions.reset_run()
        self.difficulty   = difficulty
        avatar = getattr(self.menu_screen, "avatar_choice", "boy")
        self.player       = Player(*sw.PLAYER_SPAWN, avatar=avatar)
        if resume_adventure_progress:
            self.player.score = saved_adventure["score"]
        with self._score_lock:
            self._scoreboard_value = self.player.score
            self._pending_score_deltas.clear()
            self._active_score_animation = None
            self._score_pulse_timer = 0
            while True:
                try:
                    self._score_animation_requests.get_nowait()
                except queue.Empty:
                    break
        self.ghost_entity = GhostEntity(200, SCREEN_H - 200)
        self.ghost_entity.world_w = sw.WORLD_W
        self.ghost_entity.y = sw.PLAYER_SPAWN[1]
        self._near_house = None
        self._street_return = None
        self.ghost_ai     = GhostAI()
        self.popups.clear()
        self._tot_text  = ""
        self._tot_timer = 0
        self.current_subject  = None
        self.sub_houses       = []
        self.active_sub_house = None
        self._fun_fact_timer  = 0
        self._fun_fact_decks = {}
        self._last_fun_facts = {}
        self._difficulty_popup_visible = False
        self._build_houses()
        self.player.level = 1 + sum(house["visited"] for house in self.houses)
        self.camera.snap(self.player.x + PLAYER_SIZE / 2)
        self.state = "world"
        self.sfx.start_music()

        def _greet():
            msg = self.ghost_ai.greet()
            self.ghost_entity.say(msg, 7000)
        threading.Thread(target=_greet, daemon=True).start()

        # After the greeting, remind the player about the potion superpowers
        def _potion_intro():
            import time as _time
            _time.sleep(8.5)
            if self.state == "world" and self.ghost_entity:
                self.ghost_entity.say(
                    "Psst! Click a superpower at the bottom-right of a question"
                    " to freeze time, reveal a clue, or get a formula hint!",
                    9000,
                )
        threading.Thread(target=_potion_intro, daemon=True).start()

    def _start_selected_mode(self, difficulty: str):
        selected_mode = self.game_mode
        self._start_game(
            difficulty,
            resume_adventure_progress=selected_mode == "adventure",
        )
        if selected_mode == "time_attack":
            self.game_mode = "time_attack"
            self.time_attack = TimeAttackRun()
            self.weather.set_weather("runic_drizzle")
            self._enter_mode_question()
        elif selected_mode == "boss":
            self.game_mode = "boss"
            self.boss_battle = BossBattle(difficulty)
            self.weather.set_weather("blood_moon")
            self._enter_mode_question(self.boss_battle.config["subject"])
        else:
            self.game_mode = "adventure"
            self.weather.set_weather("starry")

    def _timer_seconds_for_difficulty(self):
        return {
            "Beginner": 45,
            "Intermediate": 30,
            "Advanced": 20,
        }.get(self.difficulty, 45)

    def _enter_mode_question(self, subject_id=None):
        possible = []
        for topic, (parent, sub) in self._topic_sources.items():
            if subject_id and parent["id"] != subject_id:
                continue
            pool = QUESTIONS.get(topic, {}).get(self.difficulty, [])
            if pool:
                possible.append((topic, parent, sub, pool))
        if not possible:
            possible = [
                (topic, parent, sub, QUESTIONS.get(topic, {}).get(self.difficulty, []))
                for topic, (parent, sub) in self._topic_sources.items()
                if QUESTIONS.get(topic, {}).get(self.difficulty, [])
            ]
        if not possible:
            raise RuntimeError(f"No questions are available for {self.difficulty}.")

        topic, parent, sub, pool = random.choice(possible)
        question = dict(random.choice(pool))
        question["difficulty"] = self.difficulty
        question["topic"] = topic
        question.setdefault("step", f"{sub['label']} challenge")
        self.current_subject = parent
        self._mode_subject = sub
        self._mode_topic = topic
        self.active_sub_house = None
        self._current_question_reward_key = None
        self._question_token += 1
        timer = self._timer_seconds_for_difficulty() if self.game_mode == "boss" else None
        self.q_screen = QuestionScreen(
            question,
            sub,
            self.f_sm,
            self.f_md,
            self.f_lg,
            avatar=getattr(self.player, "avatar", "boy"),
            timer_seconds=timer,
        )
        self.potions.begin_question(self._question_token)
        self.state = "question"

    def _finish_time_attack(self):
        if not self.time_attack or self.time_attack.finished and self.state == "blitz_summary":
            return
        self.time_attack.finish()
        previous = self.save_manager.get_time_attack_scores()
        placed = self.save_manager.record_time_attack_score(self.time_attack.score)
        self.time_attack.new_record = bool(
            placed and (
                not previous
                or self.time_attack.score > previous[0]["score"]
            )
        )
        self.q_screen = None
        self.state = "blitz_summary"


    def _build_houses(self):
        """All 10 houses sit on ONE street, left to right, in world coordinates."""
        self.houses = []
        subjects = list(SUBJECTS)
        random.shuffle(subjects)

        for i, subject in enumerate(subjects):
            slot = self.street.slots[i]
            subj_copy = dict(subject)
            subj_copy["level"] = i + 1
            self.houses.append({
                "subject"    : subj_copy,
                "rect"       : slot["rect"],         # solid body (collision)
                "hover_rect" : slot["hover_rect"],   # door interaction zone
                "door_rect"  : slot["door_rect"],
                "door_cx"    : slot["door_cx"],
                "stand_pos"  : slot["stand_pos"],
                "x"          : slot["x"],
                "y"          : slot["y"],
                "visited"    : all(
                    self.topic_progress.get(sub["topic"], {}).get("visited", False)
                    for sub in subject.get("sub_houses", [])
                ),
            })

    def _progress_entries(self):
        houses_by_id = {
            house["subject"]["id"]: house
            for house in self.houses
        }
        entries = []
        for subject in SUBJECTS:
            sub_entries = []
            for sub in subject["sub_houses"]:
                progress = self.topic_progress.get(sub["topic"], {})
                sub_entries.append({
                    "sub": sub,
                    "visited": progress.get("visited", False),
                    "questions_completed": progress.get("questions_completed", 0),
                    "wrong_answers": progress.get("wrong_answers", 0),
                })

            completed = sum(entry["visited"] for entry in sub_entries)
            attempted = any(
                entry["questions_completed"] or entry["wrong_answers"]
                for entry in sub_entries
            )
            status = (
                "CLEARED" if completed == len(sub_entries)
                else "IN PROGRESS" if attempted
                else "NOT STARTED"
            )
            entries.append({
                "subject": subject,
                "sub_houses": sub_entries,
                "completed": completed,
                "total": len(sub_entries),
                "status": status,
                "visited": houses_by_id.get(subject["id"], {}).get("visited", False),
            })
        return entries

    def _save_adventure_progress(self):
        if self.game_mode == "adventure" and self.player:
            self.save_manager.save_adventure_progress(
                self.player.score,
                self.topic_progress,
                self._rewarded_question_keys,
            )

    def _question_progress_counts(self) -> tuple[int, int]:
        topics = [
            sub["topic"]
            for subject in SUBJECTS
            for sub in subject["sub_houses"]
        ]
        completed_by_topic = {}
        for topic, difficulty, question_index in self._rewarded_question_keys:
            completed_by_topic.setdefault(topic, set()).add(
                (difficulty, question_index)
            )
        completed = sum(
            min(
                self.QUESTIONS_PER_SUB_HOUSE,
                len(completed_by_topic.get(topic, set())),
            )
            for topic in topics
        )
        return completed, len(topics) * self.QUESTIONS_PER_SUB_HOUSE

    def _open_progress_window(self):
        self._progress_visible = True
        self._progress_ghost_message = ""
        self.sfx.play_menu_click()
        self.ghost_entity.clear_speech()

    def _close_progress_window(self):
        self._progress_visible = False
        self._progress_ghost_message = ""
        self.ghost_entity.clear_speech()
        self.sfx.play_menu_click()

    def _recommend_progress(self):
        entries = self._progress_entries()
        all_topics = [
            (entry, sub_entry)
            for entry in entries
            for sub_entry in entry["sub_houses"]
        ]
        unfinished = [pair for pair in all_topics if not pair[1]["visited"]]
        completed_count = sum(sub_entry["visited"] for _, sub_entry in all_topics)
        total_wrong = sum(sub_entry["wrong_answers"] for _, sub_entry in all_topics)
        total_topics = sum(entry["total"] for entry in entries)

        if not unfinished:
            if total_wrong:
                entry, sub_entry = max(
                    all_topics,
                    key=lambda pair: pair[1]["wrong_answers"],
                )
                message = (
                    f"All {completed_count}/{total_topics} topics are cleared. "
                    f"Your toughest was {sub_entry['sub']['label']} in "
                    f"{entry['subject']['label']} ({sub_entry['wrong_answers']} "
                    "wrong answers). Replay it for a clean run - that's growth!"
                )
            else:
                message = (
                    f"All {completed_count}/{total_topics} topics are cleared "
                    f"across {len(entries)} houses with zero wrong answers. "
                    "Excellent accuracy - raise the challenge and keep that streak!"
                )
        else:
            struggled = [pair for pair in all_topics if pair[1]["wrong_answers"] > 0]
            if struggled:
                entry, sub_entry = max(
                    struggled,
                    key=lambda pair: (
                        pair[1]["wrong_answers"],
                        not pair[1]["visited"],
                    ),
                )
                mistakes = sub_entry["wrong_answers"]
                noun = "answer" if mistakes == 1 else "answers"
                overall = f"{completed_count}/{total_topics}"
                if sub_entry["visited"]:
                    next_step = ""
                    if unfinished:
                        next_entry, next_sub_entry = unfinished[0]
                        next_step = (
                            f" Then tackle {next_sub_entry['sub']['label']} "
                            f"in {next_entry['subject']['label']}."
                        )
                    message = (
                        f"Overall {overall} topics are cleared. "
                        f"{sub_entry['sub']['label']} in {entry['subject']['label']} "
                        f"took {mistakes} wrong {noun}, but you cleared it. "
                        f"Revisit for a clean run.{next_step}"
                    )
                else:
                    message = (
                        f"Overall {overall} topics are cleared. "
                        f"{sub_entry['sub']['label']} in {entry['subject']['label']} "
                        f"is still uncleared after {mistakes} wrong {noun}. "
                        f"Use H for a hint, retry it, and move that house from "
                        f"{entry['completed']}/{entry['total']} to "
                        f"{entry['completed'] + 1}/{entry['total']}."
                    )
            else:
                entry, sub_entry = unfinished[0]
                message = (
                    f"Overall {completed_count}/{total_topics} topics are cleared "
                    "with no wrong answers. Your next untouched topic is "
                    f"{sub_entry['sub']['label']} in {entry['subject']['label']}. "
                    f"Clear it to move that house from {entry['completed']}/"
                    f"{entry['total']} to {entry['completed'] + 1}/{entry['total']}."
                )

        self._progress_ghost_message = message
        duration_ms = max(4000, min(18000, len(message) * 75))
        self.ghost_entity.say(message, duration_ms=duration_ms, happy=True)

    def _progress_footer_rect(self):
        panel = self._progress_window_rect
        return pygame.Rect(
            panel.x + 12, panel.bottom - 56, panel.width - 24, 42
        )

    def _progress_ghost_hitbox(self):
        footer = self._progress_footer_rect()
        return pygame.Rect(footer.x + 4, footer.y - 10, 58, 58)

    def _draw_progress_ghost_bubble(self, footer, text, font):
        if not text:
            return

        bubble = pygame.Rect(
            footer.x + 68, footer.y + 5, footer.width - 80, footer.height - 10
        )
        max_text_width = bubble.width - 20
        lines = []
        current = ""
        for word in text.split():
            candidate = f"{current} {word}".strip()
            if font.size(candidate)[0] <= max_text_width or not current:
                current = candidate
            else:
                lines.append(current)
                current = word
        if current:
            lines.append(current)

        center_y = bubble.centery
        tail = [
            (bubble.left + 5, center_y - 6),
            (bubble.left + 5, center_y + 6),
            (self._progress_ghost_hitbox().right - 2, center_y),
        ]
        fill, border = (245, 248, 255), (165, 95, 235)
        pygame.draw.polygon(self.screen, fill, tail)
        pygame.draw.polygon(self.screen, border, tail, 1)
        pygame.draw.rect(self.screen, fill, bubble, border_radius=8)
        pygame.draw.rect(self.screen, border, bubble, 1, border_radius=8)

        line_height = font.get_linesize()
        text_y = center_y - len(lines) * line_height // 2
        for line in lines:
            draw_text(
                self.screen, line, bubble.x + 10, text_y, font,
                (55, 32, 82),
            )
            text_y += line_height

    def _logical_pointer_position(self):
        mx, my = pygame.mouse.get_pos()
        if self.win_w <= 0 or self.win_h <= 0:
            return mx, my
        return (
            int(mx * SCREEN_W / self.win_w),
            int(my * SCREEN_H / self.win_h),
        )

    def _draw_progress_button(self):
        hover = self._progress_button_rect.collidepoint(
            self._logical_pointer_position()
        )
        if not hover:
            return
        highlight = pygame.Surface(self._progress_button_rect.size, pygame.SRCALPHA)
        pygame.draw.rect(
            highlight, (180, 130, 245, 45),
            highlight.get_rect(), border_radius=9,
        )
        self.screen.blit(highlight, self._progress_button_rect.topleft)
        pygame.draw.rect(
            self.screen, (235, 205, 255), self._progress_button_rect,
            2, border_radius=9,
        )

    def _draw_difficulty_popup(self):
        if not self._difficulty_popup_visible:
            return

        panel = pygame.Surface(self._difficulty_popup_rect.size, pygame.SRCALPHA)
        pygame.draw.rect(panel, (24, 18, 38, 248), panel.get_rect(), border_radius=10)
        pygame.draw.rect(panel, (185, 130, 245), panel.get_rect(), 2, border_radius=10)
        self.screen.blit(panel, self._difficulty_popup_rect.topleft)
        draw_text(
            self.screen, "CHANGE DIFFICULTY",
            self._difficulty_popup_rect.centerx,
            self._difficulty_popup_rect.y + 19,
            self.f_sm, (225, 195, 255), center=True,
        )

        choices = (
            ("Beginner", (165, 75, 245), (215, 145, 255)),
            ("Intermediate", (245, 190, 40), (255, 225, 105)),
            ("Advanced", (230, 65, 95), (255, 135, 155)),
        )
        mouse_pos = self._logical_pointer_position()
        for difficulty, ball_color, glow_color in choices:
            index = DIFFICULTIES.index(difficulty)
            option_rect = self._difficulty_option_rects[index]
            selected = difficulty == self.difficulty
            hovered = option_rect.collidepoint(mouse_pos)
            fill = (80, 58, 105, 235) if hovered else (43, 34, 60, 220)
            pygame.draw.rect(self.screen, fill, option_rect, border_radius=7)
            if selected:
                pygame.draw.rect(self.screen, (223, 190, 255), option_rect, 2, border_radius=7)
            pygame.draw.circle(self.screen, glow_color, (option_rect.x + 20, option_rect.centery), 10)
            pygame.draw.circle(
                self.screen, ball_color,
                (option_rect.x + 20, option_rect.centery), 7,
            )
            pygame.draw.circle(
                self.screen, (255, 255, 255),
                (option_rect.x + 18, option_rect.centery - 2), 2,
            )
            draw_text(
                self.screen, difficulty,
                option_rect.x + 38,
                option_rect.centery - self.f_sm.get_height() // 2,
                self.f_sm, WHITE, center=False,
            )

    def _handle_difficulty_popup_event(self, event):
        if self._difficulty_popup_visible:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self._difficulty_popup_visible = False
                self.sfx.play_menu_click()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for index, option_rect in enumerate(self._difficulty_option_rects):
                    if option_rect.collidepoint(event.pos):
                        self.difficulty = DIFFICULTIES[index]
                        break
                self._difficulty_popup_visible = False
                self.sfx.play_menu_click()
            return True

        if (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and not self._progress_visible
            and self._difficulty_badge_rect.collidepoint(event.pos)
        ):
            self._difficulty_popup_visible = True
            self.sfx.play_menu_click()
            return True
        return False

    def _draw_progress_window(self):
        panel = self._progress_window_rect
        shade = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        shade.fill((5, 7, 18, 145))
        self.screen.blit(shade, (0, 0))

        pygame.draw.rect(
            self.screen, (4, 4, 14), panel.move(0, 5), border_radius=18
        )
        pygame.draw.rect(
            self.screen, (15, 14, 30), panel, border_radius=18
        )
        pygame.draw.rect(
            self.screen, (150, 112, 200), panel, 2, border_radius=18
        )
        header = pygame.Rect(
            panel.x + 2, panel.y + 2, panel.width - 4, 96
        )
        pygame.draw.rect(
            self.screen, (24, 20, 43), header, border_radius=15
        )
        pygame.draw.line(
            self.screen, (70, 57, 98),
            (panel.x + 22, panel.y + 99),
            (panel.right - 22, panel.y + 99),
            1,
        )
        draw_text(
            self.screen, "HAUNTED HOUSE PROGRESS",
            panel.centerx, panel.y + 26, self.f_md,
            (230, 205, 255), center=True,
        )

        entries = self._progress_entries()
        house_count = sum(entry["status"] == "CLEARED" for entry in entries)
        completed_subhouses = sum(entry["completed"] for entry in entries)
        total_subhouses = sum(entry["total"] for entry in entries)
        metric_font = get_font(13, bold=True)
        metrics = (
            f"HOUSES CLEARED  {house_count}/{len(entries)}",
            f"SUB-HOUSES  {completed_subhouses}/{total_subhouses}",
        )
        metric_gap = 10
        metric_widths = [metric_font.size(text)[0] + 24 for text in metrics]
        metrics_width = sum(metric_widths) + metric_gap * (len(metrics) - 1)
        metric_x = panel.centerx - metrics_width // 2
        for text, width in zip(metrics, metric_widths):
            metric_rect = pygame.Rect(metric_x, panel.y + 46, width, 23)
            pygame.draw.rect(
                self.screen, (36, 31, 57), metric_rect, border_radius=8
            )
            pygame.draw.rect(
                self.screen, (83, 68, 112), metric_rect, 1, border_radius=8
            )
            draw_text(
                self.screen, text, metric_rect.centerx, metric_rect.centery,
                metric_font, (222, 214, 242), center=True,
            )
            metric_x = metric_rect.right + metric_gap

        tiny_font = get_font(11, bold=True)
        legend = (
            ("+ CLEARED", (116, 235, 162), (33, 65, 50)),
            ("! PRACTICE", (255, 197, 112), (72, 53, 34)),
            ("- NOT TRIED", (179, 187, 211), (43, 44, 62)),
        )
        legend_gap = 8
        legend_widths = [tiny_font.size(text)[0] + 16 for text, _, _ in legend]
        legend_width = sum(legend_widths) + legend_gap * (len(legend) - 1)
        legend_x = panel.centerx - legend_width // 2
        for (text, text_color, fill_color), width in zip(legend, legend_widths):
            legend_rect = pygame.Rect(legend_x, panel.y + 75, width, 19)
            pygame.draw.rect(
                self.screen, fill_color, legend_rect, border_radius=7
            )
            draw_text(
                self.screen, text, legend_rect.centerx, legend_rect.centery,
                tiny_font, text_color, center=True,
            )
            legend_x = legend_rect.right + legend_gap

        self._progress_close_rect = pygame.Rect(
            panel.right - 52, panel.y + 10, 38, 30
        )
        close_hover = self._progress_close_rect.collidepoint(
            self._logical_pointer_position()
        )
        pygame.draw.rect(
            self.screen, (77, 48, 80) if close_hover else (47, 33, 58),
            self._progress_close_rect,
            border_radius=7,
        )
        pygame.draw.rect(
            self.screen, (220, 174, 255), self._progress_close_rect,
            1, border_radius=7,
        )
        draw_text(
            self.screen, "X", self._progress_close_rect.centerx,
            self._progress_close_rect.centery, self.f_sm,
            (245, 232, 255), center=True,
        )

        inset, gap = 14, 12
        card_w = (panel.width - inset * 2 - gap) // 2
        card_h, row_gap, cards_y = 78, 6, panel.y + 102
        card_title_font = get_font(13, bold=True)
        card_status_font = get_font(10, bold=True)
        chip_font = get_font(11, bold=True)
        for index, entry in enumerate(entries):
            column, row = divmod(index, 5)
            card = pygame.Rect(
                panel.x + inset + column * (card_w + gap),
                cards_y + row * (card_h + row_gap),
                card_w,
                card_h,
            )
            complete = entry["status"] == "CLEARED"
            status_color = (
                (90, 220, 145) if complete
                else (255, 190, 90) if entry["status"] == "IN PROGRESS"
                else (145, 150, 175)
            )
            card_fill = (24, 23, 42)
            pygame.draw.rect(
                self.screen, (5, 5, 16), card.move(0, 3), border_radius=10
            )
            pygame.draw.rect(
                self.screen, card_fill, card, border_radius=10
            )
            pygame.draw.rect(
                self.screen, (69, 64, 91), card, 1, border_radius=10
            )
            pygame.draw.line(
                self.screen, status_color,
                (card.x + 14, card.y + 1),
                (card.right - 14, card.y + 1),
                2,
            )
            draw_text(
                self.screen, entry["subject"]["label"],
                card.centerx, card.y + 12, card_title_font,
                (239, 234, 250), center=True,
            )
            status_text = f"{entry['completed']}/{entry['total']}  {entry['status']}"
            status_width = card_status_font.size(status_text)[0] + 14
            status_badge = pygame.Rect(
                card.centerx - status_width // 2, card.y + 21,
                status_width, 15,
            )
            pygame.draw.rect(
                self.screen, (36, 34, 52), status_badge, border_radius=6
            )
            draw_text(
                self.screen, status_text, status_badge.centerx,
                status_badge.centery, card_status_font, status_color,
                center=True,
            )

            chip_w = (card.width - 16 - 8) // 3
            for sub_index, sub_entry in enumerate(entry["sub_houses"]):
                chip_row, chip_col = divmod(sub_index, 3)
                chip = pygame.Rect(
                    card.x + 8 + chip_col * (chip_w + 4),
                    card.y + 39 + chip_row * 19,
                    chip_w,
                    17,
                )
                if sub_entry["visited"]:
                    chip_color = (30, 65, 52)
                    border_color = (61, 118, 85)
                    mark_color = (128, 242, 165)
                    label_color = (229, 248, 235)
                    mark = "+"
                elif sub_entry["wrong_answers"]:
                    chip_color = (72, 52, 35)
                    border_color = (130, 93, 52)
                    mark_color = (255, 196, 105)
                    label_color = (255, 239, 214)
                    mark = "!"
                else:
                    chip_color = (36, 37, 55)
                    border_color = (63, 65, 88)
                    mark_color = (168, 177, 201)
                    label_color = (224, 227, 239)
                    mark = "-"
                pygame.draw.rect(
                    self.screen, chip_color, chip, border_radius=5
                )
                pygame.draw.rect(
                    self.screen, border_color, chip, 1, border_radius=5
                )
                draw_text(
                    self.screen, mark, chip.x + 10, chip.centery,
                    chip_font, mark_color, center=True,
                )
                label_center = (chip.x + 18 + chip.right - 5) // 2
                draw_text(
                    self.screen, sub_entry["sub"]["label"],
                    label_center, chip.centery, chip_font,
                    label_color, center=True,
                )

        footer = self._progress_footer_rect()
        pygame.draw.rect(
            self.screen, (5, 6, 16), footer.move(0, 2), border_radius=10
        )
        pygame.draw.rect(
            self.screen, (27, 30, 48), footer, border_radius=10
        )
        pygame.draw.rect(
            self.screen, (83, 99, 132), footer, 1, border_radius=10
        )
        ghost_hitbox = self._progress_ghost_hitbox()
        if ghost_hitbox.collidepoint(self._logical_pointer_position()):
            pygame.draw.rect(
                self.screen, (205, 165, 255), ghost_hitbox,
                1, border_radius=10,
            )
        draw_ghost(
            self.screen, footer.x + 10, footer.y - 4,
            self.ghost_entity.frame, self.ghost_entity.speaking,
            avatar=self.player.avatar,
            angry=self.ghost_entity.anger_level > 0,
            happy=self.ghost_entity.happy,
        )
        message = self._progress_ghost_message
        if self.ghost_entity.speech_text != message:
            message = ""
        self._draw_progress_ghost_bubble(footer, message, tiny_font)
        draw_text(
            self.screen, "Click the ghost for advice  |  P or ESC to close",
            panel.centerx, panel.bottom - 7, tiny_font,
            (165, 170, 195), center=True,
        )

    # ── Build sub-houses for a subject world ───────────────
    def _build_sub_houses(self, subject: dict):
        self.sub_houses = []
        subs   = subject["sub_houses"]
        total  = len(subs)
        gap    = (SCREEN_W - 120) // total
        base_y = SCREEN_H - 300

        for i, sub in enumerate(subs):
            sx    = 60 + i * gap
            rect  = pygame.Rect(sx, base_y, 120, 160)
            topic = sub["topic"]
            prog  = self.topic_progress.setdefault(
                topic, {
                    "q_index": 0, "visited": False,
                    "questions_completed": 0, "wrong_answers": 0,
                }
            )
            self.sub_houses.append({
                "sub"        : sub,
                "rect"       : rect,
                "hover_rect" : rect.inflate(30, 30),
                "x"          : sx,
                "y"          : base_y,
                "visited"    : prog["visited"],
                "q_index"    : prog["q_index"],
                "questions_completed": prog["questions_completed"],
            })

    # ── Score popup helper ────────────────────────────────
    def _add_popup(self, delta: int, position=None):
        text = f"+{delta}" if delta > 0 else str(delta)
        if position is None:
            px = int(self.player.x) + 10
            py = int(self.player.y) - 20
        else:
            px, py = position
        self.popups.append([text, px, py, 255, 0])

    def _queue_score_animation(self, delta: int):
        if delta:
            self._score_animation_requests.put(int(delta))

    def _update_score_animations(self, dt: int):
        with self._score_lock:
            while True:
                try:
                    delta = self._score_animation_requests.get_nowait()
                except queue.Empty:
                    break
                self._pending_score_deltas.append(delta)

        if self.state not in ("world", "subject_world", "question"):
            self._active_score_animation = None
            self._pending_score_deltas.clear()
            with self._score_lock:
                if self.player:
                    self._scoreboard_value = self.player.score
            return

        if self._score_pulse_timer > 0:
            self._score_pulse_timer = max(0, self._score_pulse_timer - dt)

        if self._active_score_animation is None and self._pending_score_deltas:
            delta = self._pending_score_deltas.pop(0)
            if delta > 0:
                ghost = self.ghost_entity
                start = (
                    int(ghost.x) + 22,
                    int(ghost.y) + 22,
                ) if ghost else SCOREBOARD_CANDY_CENTER
                duration = 850
            else:
                start = SCOREBOARD_CANDY_CENTER
                duration = 520
            self._active_score_animation = {
                "delta": delta,
                "start": start,
                "elapsed": 0,
                "duration": duration,
            }

        animation = self._active_score_animation
        if animation:
            animation["elapsed"] = min(
                animation["duration"], animation["elapsed"] + dt
            )
            if animation["elapsed"] >= animation["duration"]:
                delta = animation["delta"]
                self._scoreboard_value = max(0, self._scoreboard_value + delta)
                self._score_pulse_timer = 650
                self._add_popup(
                    delta,
                    (SCOREBOARD_VALUE_CENTER[0] - 14, SCOREBOARD_VALUE_CENTER[1] + 18),
                )
                self._active_score_animation = None

        if self._active_score_animation is None and not self._pending_score_deltas and self.player:
            with self._score_lock:
                if self._score_animation_requests.empty():
                    self._scoreboard_value = self.player.score

    def _draw_score_animation(self):
        animation = self._active_score_animation
        if not animation:
            return

        progress = animation["elapsed"] / max(1, animation["duration"])
        eased = progress * progress * (3 - 2 * progress)
        delta = animation["delta"]
        if delta > 0:
            start_x, start_y = animation["start"]
            end_x, end_y = SCOREBOARD_VALUE_CENTER
            candy_x = int(start_x + (end_x - start_x) * eased)
            candy_y = int(start_y + (end_y - start_y) * eased - math.sin(math.pi * progress) * 62)
            alpha = 255 if progress < 0.82 else int(255 * (1 - progress) / 0.18)
            scale = 0.65 + 0.28 * math.sin(math.pi * progress)
            draw_wrapped_candy(
                self.screen, candy_x, candy_y, scale=scale,
                angle=-25 + 340 * progress, alpha=alpha,
            )
            for index in range(3):
                phase = progress * 10 + index * 2 * math.pi / 3
                sparkle = pygame.Surface((10, 10), pygame.SRCALPHA)
                sparkle_alpha = int(alpha * (0.45 + 0.45 * math.sin(phase) ** 2))
                pygame.draw.circle(sparkle, (255, 239, 160, sparkle_alpha), (5, 5), 4)
                pygame.draw.circle(sparkle, (255, 255, 230, sparkle_alpha), (5, 5), 2)
                self.screen.blit(
                    sparkle,
                    (int(candy_x + math.cos(phase) * 23) - 5,
                     int(candy_y + math.sin(phase) * 16) - 5),
                )
            return

        count = min(abs(delta), 8)
        for index in range(count):
            spread = 0 if count == 1 else 2 * index / (count - 1) - 1
            angle = spread * 0.4
            distance = 10 + 48 * eased
            candy_x = int(SCOREBOARD_CANDY_CENTER[0] + math.cos(angle) * distance)
            candy_y = int(SCOREBOARD_CANDY_CENTER[1] + math.sin(angle) * distance)
            alpha = int(255 * (1 - progress) ** 1.2)
            draw_wrapped_candy(
                self.screen, candy_x, candy_y,
                scale=0.66 * (1 - progress * 0.4),
                angle=20 + index * 34 + 100 * progress,
                alpha=alpha,
            )

    # ── Trick-or-treat announcement ───────────────────────
    def _announce(self, text: str, duration=2800):
        self._tot_text  = text
        self._tot_timer = duration

    # ── Main loop ─────────────────────────────────────────
    def run(self):
        running = True
        while running:
            dt     = self.clock.tick(FPS)
            events = pygame.event.get()

            for event in events:
                if event.type == pygame.QUIT:
                    running = False
                elif event.type in (
                    pygame.VIDEORESIZE,
                    pygame.WINDOWRESIZED,
                    pygame.WINDOWSIZECHANGED,
                ):
                    if event.type == pygame.VIDEORESIZE:
                        self.win_w, self.win_h = event.size
                    else:
                        self.win_w, self.win_h = event.x, event.y
                    self.window = pygame.display.set_mode(
                        (self.win_w, self.win_h), pygame.RESIZABLE)
                elif event.type == pygame.FINGERDOWN:
                    touch_pos = (int(event.x * SCREEN_W), int(event.y * SCREEN_H))
                    event = pygame.event.Event(
                        pygame.MOUSEBUTTONDOWN,
                        {"button": 1, "pos": touch_pos},
                    )
                elif hasattr(event, "pos"):
                    event.pos = (
                        int(event.pos[0] * SCREEN_W / self.win_w),
                        int(event.pos[1] * SCREEN_H / self.win_h),
                    )

                if event.type == pygame.MOUSEBUTTONDOWN:
                    now = pygame.time.get_ticks()
                    px, py = event.pos
                    lx, ly, last_time = self._last_click
                    distance = abs(px - lx) + abs(py - ly)
                    if distance <= 12 and now - last_time < 180:
                        continue
                    self._last_click = (px, py, now)

                result = self._handle_event(event)
                if result == "quit":
                    running = False
                    break

            self._update(dt)
            self._draw()
            pygame.transform.smoothscale(self.screen, (self.win_w, self.win_h), self.window)
            pygame.display.flip()

        pygame.quit()
        sys.exit()

    # ── Event routing ─────────────────────────────────────
    def _handle_event(self, event):
        if self.state == "menu":
            r = self.menu_screen.handle_event(event)
            if r == "transition":
                self.sfx.play_menu_click()
            elif r == "quit":
                return "quit"

        elif self.state == "avatar":
            r = self.avatar_screen.handle_event(event)
            if r in ("boy", "girl"):
                self.sfx.play_menu_click()
                self.menu_screen.avatar_choice = r
                self.avatar_screen.avatar_choice = r
            elif r == "play":
                self.sfx.play_menu_click()
                self.menu_screen.avatar_choice = self.avatar_screen.avatar_choice
                self.state = "mode"
            elif r == "back":
                self.sfx.play_menu_click()
                self.state = "menu"
                self.sfx.play_intro()

        elif self.state == "mode":
            r = self.mode_screen.handle_event(event)
            if r == "back":
                self.sfx.play_menu_click()
                self.state = "menu"
                self.sfx.play_intro()
            elif r in ("adventure", "time_attack", "boss"):
                self.sfx.play_menu_click()
                self.game_mode = r
                self.difficulty_screen.set_current_difficulty(self.difficulty)
                self.state = "difficulty"

        elif self.state in self.extra_screens:
            r = self.extra_screens[self.state].handle_event(event)
            if r == "back":
                self.sfx.play_menu_click()
                self.state = "menu"
                self.sfx.play_intro()

        elif self.state == "difficulty":
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.sfx.play_menu_click()
                self.state = "mode"
            else:
                r = self.difficulty_screen.handle_event(event)
                if r == "confirming":
                    self.sfx.play_menu_click()
                elif r in DIFFICULTIES:
                    self.sfx.play_menu_click()
                    self._start_selected_mode(r)

        elif self.state == "world":
            if self._handle_difficulty_popup_event(event):
                return None
            elif event.type == pygame.KEYDOWN:
                if self._progress_visible:
                    if event.key in (pygame.K_ESCAPE, pygame.K_p):
                        self._close_progress_window()
                elif event.key == pygame.K_p:
                    self._open_progress_window()
                elif event.key == pygame.K_ESCAPE:
                    self.state = "menu"
                    self.sfx.play_intro()
                elif event.key in (pygame.K_e, pygame.K_RETURN, pygame.K_SPACE):
                    self._try_enter_house()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self._progress_visible:
                    if self._progress_ghost_hitbox().collidepoint(event.pos):
                        self.sfx.play_menu_click()
                        self._recommend_progress()
                    elif (
                        self._progress_close_rect.collidepoint(event.pos)
                        or not self._progress_window_rect.collidepoint(event.pos)
                    ):
                        self._close_progress_window()
                elif self._progress_button_rect.collidepoint(event.pos):
                    self._open_progress_window()

        elif self.state == "subject_world":
            if self._handle_difficulty_popup_event(event):
                return None
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    # Return to street
                    self.state = "world"
                    self.current_subject = None
                    self._return_to_street()
                    self.sfx.start_music()
                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    if self._enter_cooldown <= 0:
                        self.sfx.play_door_knock()
                        self._try_enter_sub_house()
                if event.key == pygame.K_h and self.q_screen:
                    self._request_hint()

        elif self.state == "question":
            timer_target = "run" if self.game_mode == "time_attack" else "question"
            if self.q_screen and not self.q_screen.confirmed and self.potions.handle_event(
                event, self.q_screen, self._question_token, timer_target
            ):
                return None
            is_hint_key = event.type == pygame.KEYDOWN and event.key == pygame.K_h
            if self.q_screen and is_hint_key:
                self._request_hint()
            elif self.q_screen:
                action = self.q_screen.handle_event(event)
                if action == "close":
                    self.sfx.play_menu_click()
                    if self.game_mode == "time_attack":
                        self._finish_time_attack()
                    elif self.game_mode == "boss":
                        self.q_screen = None
                        self.boss_battle = None
                        self.game_mode = "adventure"
                        self.state = "menu"
                        self.sfx.play_intro()
                    else:
                        self.q_screen = None
                        self.active_sub_house = None
                        self.state = "subject_world"

        elif self.state == "blitz_summary":
            if self.time_attack and self.time_attack.handle_event(event) == "menu":
                self.state = "menu"
                self.sfx.play_intro()

        elif self.state == "boss_result":
            if self.boss_battle and self.boss_battle.handle_event(event) == "menu":
                self.state = "menu"
                self.sfx.play_intro()

        elif self.state == "gameover":
            if self.gameover_screen:
                r = self.gameover_screen.handle_event(event)
                if r == "retry":
                    self._start_game(self.difficulty)
                if r == "menu":
                    self.state = "menu"
                    self.sfx.play_intro()

        elif self.state == "win":
            if self.win_screen:
                r = self.win_screen.handle_event(event)
                if r == "menu":
                    self.state = "menu"
                    self.sfx.play_intro()

        return None

    # ── Enter a main street house (opens subject world) ───
    def _try_enter_house(self):
        """Enter the house whose door zone currently holds the player (else do nothing)."""
        if self.state != "world" or self._enter_cooldown > 0:
            return
        index = self.street.nearest_house(self.player.feet_rect().center)
        if index is None or index >= len(self.houses):
            return
        self.sfx.play_door_knock()
        self._enter_subject_world(self.houses[index])

    def _return_to_street(self):
        """Put the player back in front of the door they came out of."""
        if self._street_return is not None:
            self.player.x, self.player.y = self._street_return
            self.player.rect.topleft = (int(self.player.x), int(self.player.y))
        self.ghost_entity.world_w = sw.WORLD_W
        self.ghost_entity.x = max(0, self.player.x - 70)
        self.ghost_entity.y = self.player.y
        self.camera.snap(self.player.x + PLAYER_SIZE / 2)
        self._near_house = None
        if self.game_mode == "adventure":
            self.weather.set_weather("starry")

    def _enter_subject_world(self, house: dict):
        subject = house["subject"]
        self.current_subject = subject
        self.active_house    = house
        self.save_manager.unlock_topic(subject["id"])
        if subject["id"] in ("python", "binary"):
            self.weather.set_weather("runic_drizzle")
        elif subject["id"] in ("logic", "linear_algebra"):
            self.weather.set_weather("spectral_mist")
        else:
            self.weather.set_weather("starry")

        # Build sub-houses for this subject
        self._build_sub_houses(subject)

        self._street_return = tuple(house["stand_pos"])
        self.ghost_entity.world_w = SCREEN_W
        self._near_house = None

        # Enter at the center of the subject world, on its lower walking lane.
        self.player.x = (SCREEN_W - PLAYER_SIZE) // 2
        self.player.y = SCREEN_H - 180
        self.player.rect.topleft = (int(self.player.x), int(self.player.y))
        self.ghost_entity.x = max(0, self.player.x - 90)
        self.ghost_entity.y = self.player.y

        # Brief grace period: ignore Enter/Space for the first 500 ms
        self._enter_cooldown = 500

        # Show a shuffled fact without repeating until this dimension's deck is used.
        fact_deck = self._fun_fact_decks.get(subject["id"], [])
        if not fact_deck:
            facts = [subject.get("fun_fact", "")]
            facts.extend(subject.get("fun_facts", []))
            fact_deck = [fact for fact in facts if fact]
            random.shuffle(fact_deck)
            last_fact = self._last_fun_facts.get(subject["id"])
            if len(fact_deck) > 1 and fact_deck[-1] == last_fact:
                fact_deck[0], fact_deck[-1] = fact_deck[-1], fact_deck[0]
        self._fun_fact_text = fact_deck.pop() if fact_deck else ""
        self._fun_fact_decks[subject["id"]] = fact_deck
        self._last_fun_facts[subject["id"]] = self._fun_fact_text
        self._fun_fact_total = fun_fact_duration_ms(self._fun_fact_text)
        self._fun_fact_timer = self._fun_fact_total

        self.state = "subject_world"
        self.sfx.play_entering_house()   # on entre dans la maison hantée

        # Ghost says the fun fact (also non-blocking AI flavour)
        def _world_greet():
            msg = self.ghost_ai.world_greet(subject["id"], subject["label"])
            self.ghost_entity.say(msg, 8000)
        threading.Thread(target=_world_greet, daemon=True).start()

    

    def _is_sub_house_locked(self, index: int) -> bool:
        return any(not sh["visited"] for sh in self.sub_houses[:index])


# ── Try to enter a sub-house ──────────────────────────
    def _try_enter_sub_house(self):
        if not getattr(self, "sub_houses", None):
            return

        px, py = self.player.rect.center
        closest_sh = None
        closest_index = None
        min_dist = float("inf")

        for index, sh in enumerate(self.sub_houses):
            # Cas 1 : la sous-maison possède un pygame.Rect ("rect" ou "door_rect")
            rect = sh.get("door_rect") or sh.get("rect")
            if isinstance(rect, pygame.Rect):
                if self.player.rect.colliderect(rect.inflate(32, 32)):
                    dist = ((px - rect.centerx) ** 2 + (py - rect.centery) ** 2) ** 0.5
                    if dist < min_dist:
                        min_dist = dist
                        closest_sh = sh
                        closest_index = index
            # Cas 2 : la sous-maison stocke ses coordonnées (x, y)
            elif "x" in sh and "y" in sh:
                cx = sh["x"] + sh.get("w", 0) // 2
                cy = sh["y"] + sh.get("h", 0) // 2
                dist = ((px - cx) ** 2 + (py - cy) ** 2) ** 0.5
                if dist < 110 and dist < min_dist:
                    min_dist = dist
                    closest_sh = sh
                    closest_index = index

        if closest_sh is not None and closest_index is not None:
            if hasattr(self, "sfx") and hasattr(self.sfx, "play_menu_click"):
                self.sfx.play_menu_click()
            if self._is_sub_house_locked(closest_index):
                if self.ghost_entity:
                    self.ghost_entity.intercept(self.player.x, self.player.y)
                return
            self._enter_sub_house(closest_sh)

    def _enter_sub_house(self, sh: dict, continue_session: bool = False):
        """Start or continue a randomized question run at the selected difficulty."""
        sub        = sh["sub"]
        topic      = sub["topic"]
        self.save_manager.unlock_topic(topic)
        topic_data = QUESTIONS.get(topic, {})
        pool = list(topic_data.get(self.difficulty, []))
        if len(pool) < self.QUESTIONS_PER_SUB_HOUSE:
            if hasattr(self, "ghost_entity"):
                self.ghost_entity.say(
                    f"Not enough {self.difficulty} questions in this house yet... boo!"
                )
            return

        prog = self.topic_progress.setdefault(
            topic, {"q_index": 0, "visited": False, "questions_completed": 0}
        )
        sequence = prog.get("question_sequence")
        session_matches = (
            prog.get("session_difficulty") == self.difficulty
            and isinstance(sequence, list)
            and len(sequence) == self.QUESTIONS_PER_SUB_HOUSE
            and all(
                isinstance(index, int) and 0 <= index < len(pool)
                for index in sequence
            )
            and isinstance(prog.get("question_position", 0), int)
            and 0 <= prog.get("question_position", 0) < len(sequence)
        )
        if not continue_session or not session_matches:
            if not session_matches or prog.get("questions_completed", 0) >= self.QUESTIONS_PER_SUB_HOUSE:
                sequence = random.sample(range(len(pool)), self.QUESTIONS_PER_SUB_HOUSE)
                previous_indices = set(prog.get("last_question_indices", []))
                if len(pool) > self.QUESTIONS_PER_SUB_HOUSE and set(sequence) == previous_indices:
                    alternatives = [i for i in range(len(pool)) if i not in previous_indices]
                    sequence[random.randrange(len(sequence))] = random.choice(alternatives)
                    random.shuffle(sequence)

                previous_first = prog.get("last_question_first_index")
                if len(pool) > 1 and sequence[0] == previous_first:
                    swap_index = next(
                        (i for i in range(1, len(sequence)) if sequence[i] != previous_first),
                        None,
                    )
                    if swap_index is not None:
                        sequence[0], sequence[swap_index] = sequence[swap_index], sequence[0]

                prog["question_sequence"] = sequence
                prog["question_position"] = 0
                prog["session_difficulty"] = self.difficulty
                prog["questions_completed"] = 0
                prog["last_question_indices"] = sequence.copy()
                prog["last_question_first_index"] = sequence[0]
                sh["questions_completed"] = 0

        sequence = prog["question_sequence"]
        position = prog.get("question_position", 0)
        idx = sequence[position]
        self._current_question_reward_key = (topic, self.difficulty, idx)
        question = dict(pool[idx])
        step_label = question.get("step", "").split(" - ", 1)[-1]
        question["step"] = (
            f"Get 1 right to clear - {step_label or 'Challenge'}"
        )
        question["difficulty"] = self.difficulty

        self.active_sub_house = sh
        self.q_screen = QuestionScreen(
            question,
            {
                "id": sub["id"],
                "label": sub["label"],
                "emoji": sub.get("emoji", ""),
                "color": sub.get("color", (255, 200, 85)),
            },
            self.f_sm,
            self.f_md,
            self.f_lg,
            avatar=getattr(self.player, "avatar", "boy"),
            timer_seconds=self._timer_seconds_for_difficulty(),
        )
        self._question_token += 1
        self.potions.begin_question(self._question_token)
        self.state = "question"
        self.sfx.play_entering_house()   # Entering_house.mp3 – ambiance action/horreur

    # ── Hint request ──────────────────────────────────────
    def _request_hint(self):
        if not self.q_screen or self._hint_pending:
            return
        if self.player.score < abs(POINTS_HINT):
            message = "You need at least 2 points to get a hint!"
            duration_ms = fun_fact_duration_ms(message)
            self.q_screen.set_hint(message, duration_ms)
            self.ghost_entity.say(message, duration_ms)
            return
        self._hint_pending = True
        question = self.q_screen.question

        def _fetch():
            score_ref = [0]
            hint, deduction = self.ghost_ai.give_hint(question, score_ref)
            with self._score_lock:
                score_before = self.player.score
                self.player.add_score(deduction)
                self._queue_score_animation(self.player.score - score_before)
            self._save_adventure_progress()
            self.sfx.play_hint()
            duration_ms = 10_000
            if self.q_screen:
                self.q_screen.set_hint(hint, duration_ms)
            self.ghost_entity.say(hint, duration_ms)
            self._hint_pending = False

        threading.Thread(target=_fetch, daemon=True).start()

    # ── Update ────────────────────────────────────────────
    def _update(self, dt: int):
        self.sfx.update(dt)   # advance music crossfades each frame
        dt_seconds = dt / 1000.0
        self.progression.update(dt_seconds)
        self.potions.update(dt_seconds)
        self.weather.update(dt_seconds)
        if self.boss_battle:
            self.boss_battle.update(dt_seconds)

        if self.state == "menu":
            self.menu_screen.update(dt)
            transition = self.menu_screen.consume_transition()
            if transition == "play":
                self.state = "mode"
                self._scene_transition_alpha = 255
            elif transition == "avatar":
                self.avatar_screen.avatar_choice = self.menu_screen.avatar_choice
                self.state = "avatar"
                self._scene_transition_alpha = 255
            elif transition in self.extra_screens:
                self.state = transition
                if transition == "shop":
                    self.extra_screens["shop"].avatar = self.menu_screen.avatar_choice
                self._scene_transition_alpha = 255
        elif self.state == "mode":
            self.mode_screen.update(dt_seconds)
        elif self.state in self.extra_screens:
            self.extra_screens[self.state].update(dt_seconds)
        elif self.state == "difficulty":
            self.difficulty_screen.update(dt / 1000.0)
            selected = self.difficulty_screen.consume_confirmation()
            if selected in DIFFICULTIES:
                self._start_selected_mode(selected)

        if self.state != "menu" and self._scene_transition_alpha > 0:
            self._scene_transition_alpha = max(0, self._scene_transition_alpha - dt * 0.72)

        # Popups
        for p in self.popups:
            p[4] += dt
            p[3]  = max(0, 255 - int(p[4] / 1200 * 255))
        self.popups = [p for p in self.popups if p[3] > 0]
        self._update_score_animations(dt)

        # Trick-or-treat announcement
        if self._tot_timer > 0:
            self._tot_timer -= dt

        # Fun-fact timer (counts DOWN)
        if self._fun_fact_timer > 0:
            self._fun_fact_timer -= dt

        # Enter-cooldown after entering a world
        if self._enter_cooldown > 0:
            self._enter_cooldown = max(0, self._enter_cooldown - dt)

        if self.state == "world":
            self.zombie_manager.update(dt / 1000.0)
            keys = pygame.key.get_pressed()
            self.player.update(keys, world_w=sw.WORLD_W, solids=self.street.solids,
                               min_y=sw.PLAYER_MIN_Y, max_y=sw.PLAYER_MAX_Y)
            self.camera.update(self.player.x + PLAYER_SIZE / 2, dt)
            self._near_house = self.street.nearest_house(self.player.feet_rect().center)
            moving = any(keys[k] for k in (pygame.K_LEFT, pygame.K_RIGHT,
                                            pygame.K_UP,   pygame.K_DOWN,
                                            pygame.K_a,    pygame.K_d,
                                            pygame.K_w,    pygame.K_s))
            if moving and self.player.frame % 20 == 0:
                self.sfx.play_footstep()
            house_positions = [h["stand_pos"] for h in self.houses]
            self.ghost_entity.update(self.player.x, self.player.y, dt,
                                     house_positions=house_positions)

        elif self.state == "subject_world":
            keys = pygame.key.get_pressed()
            self.player.update(keys)
            moving = any(keys[k] for k in (pygame.K_LEFT, pygame.K_RIGHT,
                                            pygame.K_UP,   pygame.K_DOWN,
                                            pygame.K_a,    pygame.K_d,
                                            pygame.K_w,    pygame.K_s))
            if moving and self.player.frame % 20 == 0:
                self.sfx.play_footstep()
            sh_positions = [(sh["x"] + 60, sh["y"] + 80) for sh in self.sub_houses]
            self.ghost_entity.update(self.player.x, self.player.y, dt,
                                     house_positions=sh_positions)

        elif self.state == "question":
            if self.game_mode == "time_attack" and self.time_attack:
                if self.time_attack.update(
                    dt_seconds,
                    frozen=self.potions.is_frozen_for("run"),
                ):
                    self._finish_time_attack()
            if self.q_screen:
                self.q_screen.timer_frozen = self.potions.is_frozen_for("question")
                result = self.q_screen.update(dt)
                if result:
                    self._handle_question_result(result)
            self.ghost_entity.update(self.player.x, self.player.y, dt,
                                     house_positions=None)
            if self.q_screen and self.q_screen.confirmed:
                self.ghost_entity.clear_speech()

    # ── Handle question answer ────────────────────────────
    def _handle_question_result(self, result: str):
        if self.game_mode in ("time_attack", "boss"):
            self._handle_mode_question_result(result)
            return

        sh = self.active_sub_house
        if not sh:
            self.q_screen = None
            self.state = "subject_world"
            return

        sub     = sh["sub"]
        correct = (result == "correct")

        prog = self.topic_progress.setdefault(
            sub["topic"], {
                "q_index": 0, "visited": False,
                "questions_completed": 0, "wrong_answers": 0,
            }
        )
        question_reward_key = self._current_question_reward_key
        already_rewarded = question_reward_key in self._rewarded_question_keys
        topic_pool = QUESTIONS.get(sub["topic"], {}).get(self.difficulty, [])
        elapsed = self._question_elapsed_seconds()
        progression_result = self.progression.record_answer(
            correct,
            elapsed_seconds=elapsed,
            topic=sub["topic"],
            eligible_reward=correct and not already_rewarded,
        )
        self.streak = self.progression.streak
        if progression_result["candy"]:
            self.popups.append([
                f"+{progression_result['candy']} Candy",
                int(self.player.x) + 10, int(self.player.y) - 48, 255, 0,
            ])
        if not correct:
            prog["wrong_answers"] = prog.get("wrong_answers", 0) + 1
        if correct:
            prog["question_position"] = prog.get("question_position", 0) + 1
            prog["q_index"] = (prog.get("q_index", 0) + 1) % max(1, len(topic_pool))
        sh["q_index"] = prog["q_index"]

        # 2. Mise à jour sécurisée du score et de la série (streak)
        if not correct:
            delta = POINTS_WRONG
        elif already_rewarded:
            delta = 0
        else:
            delta = POINTS_CORRECT
        with self._score_lock:
            score_before = getattr(getattr(self, "player", None), "score", None)
            if hasattr(self, "score"):
                self.score = max(0, self.score + delta)
            elif hasattr(self, "points"):
                self.points = max(0, self.points + delta)
            elif hasattr(self, "candies"):
                self.candies = max(0, self.candies + delta)
            elif hasattr(self, "player") and hasattr(self.player, "score"):
                self.player.score = max(0, self.player.score + delta)
            else:
                self.score = max(0, delta)
            if score_before is not None and hasattr(self.player, "score"):
                self._queue_score_animation(self.player.score - score_before)

        if correct and question_reward_key is not None:
            self._rewarded_question_keys.add(question_reward_key)

        # 3. Effets sonores et réaction de Specto
        if correct:
            if hasattr(self, "sfx") and hasattr(self.sfx, "play_correct"):
                self.sfx.play_correct()
            msg = (
                getattr(self.q_screen, "reaction_text", "")
                or random_correct_reaction()
            )
        else:
            if hasattr(self, "sfx") and hasattr(self.sfx, "play_wrong"):
                self.sfx.play_wrong()
            msg = (
                getattr(self.q_screen, "reaction_text", "")
                or random_wrong_reaction()
            )

        if correct and hasattr(self, "ghost_entity"):
            self.ghost_entity.calm_down()
        if hasattr(self, "ghost_entity"):
            self.ghost_entity.say(msg, duration_ms=2600, happy=correct)
        if correct:
            if self.q_screen:
                self.q_screen.set_reaction(msg, happy=True)
        else:
            if self.q_screen:
                self.q_screen.reset_after_wrong()
                self.q_screen.set_reaction(msg, shake=True)
            self._save_adventure_progress()
            return

        if correct:
            completed = prog.get("questions_completed", 0) + 1
            prog["questions_completed"] = completed
            sh["questions_completed"] = completed
            sh["visited"] = True
            prog["visited"] = True

        self.q_screen         = None
        self.active_sub_house = None
        self._current_question_reward_key = None
        self.state            = "subject_world"

        # ── Subject completion: all three sub-houses must finish their questions. ──
        all_sub_cleared = all(s["visited"] for s in self.sub_houses)
        if all_sub_cleared and self.active_house and not self.active_house["visited"]:
            self.active_house["visited"] = True
            self.player.next_level()
            self.sfx.play_level_up()

        self._save_adventure_progress()

        # Win condition: all main houses visited + score threshold
        if all(h["visited"] for h in self.houses):
            if self.player.score >= 20:
                self.progression.complete_adventure()
                self.win_screen = WinScreen(
                    self.player.score, self.f_sm, self.f_md, self.f_lg,
                    levels_cleared=len(self.houses))
                self.state = "win"
                self.sfx.play_intro()
            else:
                self.gameover_screen = GameOverScreen(
                    self.player.score, self.f_sm, self.f_md, self.f_lg)
                self.state = "gameover"
                self.sfx.play_intro()

    def _question_elapsed_seconds(self):
        if not self.q_screen:
            return 0.0
        if (
            self.q_screen.timer_seconds is not None
            and self.q_screen.timer_remaining_ms is not None
        ):
            elapsed_ms = (
                self.q_screen.timer_seconds * 1000
                - self.q_screen.timer_remaining_ms
            )
            return max(0.0, elapsed_ms / 1000.0)
        return max(0.0, self.q_screen._t / 1000.0)

    def _handle_mode_question_result(self, result):
        if not self.q_screen:
            return
        correct = result == "correct"
        elapsed = self._question_elapsed_seconds()
        progression_result = self.progression.record_answer(
            correct,
            elapsed_seconds=elapsed,
            topic=self._mode_topic,
        )
        self.streak = self.progression.streak
        if progression_result["candy"]:
            self.popups.append([
                f"+{progression_result['candy']} Candy",
                SCREEN_W // 2, 92, 255, 0,
            ])

        score_delta = 0
        if correct:
            score_delta = POINTS_CORRECT
            if self.game_mode == "time_attack":
                score_delta += max(0, self.time_attack.streak) * 2
        elif self.game_mode == "boss":
            score_delta = POINTS_WRONG
        if score_delta and self.player:
            with self._score_lock:
                before = self.player.score
                self.player.score = max(0, self.player.score + score_delta)
                self._queue_score_animation(self.player.score - before)

        if correct:
            self.sfx.play_correct()
            message = self.q_screen.reaction_text or random_correct_reaction()
            self.ghost_entity.calm_down()
            self.ghost_entity.say(message, duration_ms=2200, happy=True)
            if self.game_mode == "time_attack":
                self.time_attack.record_answer(True, score_delta)
                self.popups.append([
                    "+2s", SCREEN_W // 2 + 95, 98, 255, 0,
                ])
                if self.time_attack.finished:
                    self._finish_time_attack()
                    return
                self._enter_mode_question()
            else:
                outcome = self.boss_battle.answer(True)
                if outcome == "victory":
                    if not self.boss_battle.chest_claimed:
                        self.save_manager.award_candies(50)
                        self.boss_battle.chest_claimed = True
                        self.progression.check_candy_collection()
                    self.q_screen = None
                    self.state = "boss_result"
                else:
                    self._enter_mode_question(self.boss_battle.config["subject"])
        else:
            self.sfx.play_wrong()
            message = self.q_screen.reaction_text or random_wrong_reaction()
            self.ghost_entity.say(message, duration_ms=2400)
            if self.game_mode == "time_attack":
                self.time_attack.record_answer(False)
                self.popups.append([
                    "-3s", SCREEN_W // 2 + 95, 98, 255, 0,
                ])
                if self.time_attack.finished:
                    self._finish_time_attack()
                    return
                self._enter_mode_question()
            else:
                outcome = self.boss_battle.answer(False)
                if outcome == "defeat":
                    self.q_screen = None
                    self.state = "boss_result"
                else:
                    self.q_screen.reset_after_wrong()
                    self.q_screen.set_reaction(message, shake=True)

    # ── Draw ──────────────────────────────────────────────
    def _draw(self):
        if self.state == "menu":
            self.menu_screen.candy_balance = self.save_manager.get_balance()
            self.menu_screen.draw(self.screen)

        elif self.state == "avatar":
            self.avatar_screen.draw(self.screen)

        elif self.state == "mode":
            self.mode_screen.draw(self.screen)

        elif self.state == "difficulty":
            self.difficulty_screen.draw(self.screen)

        elif self.state in self.extra_screens:
            self.extra_screens[self.state].draw(self.screen)

        elif self.state == "world":
            self._draw_world()

        elif self.state in ("subject_world", "question"):
            self._draw_subject_world()
            if self.state == "question" and self.q_screen:
                self.q_screen.draw(self.screen)
                self.potions.draw_hud(self.screen)
                self.progression.draw_combo_hud(self.screen)
                if self.game_mode == "time_attack" and self.time_attack:
                    self.time_attack.draw_hud(
                        self.screen,
                        frozen=self.potions.is_frozen_for("run"),
                    )
                if self.game_mode == "boss" and self.boss_battle:
                    self.boss_battle.draw_hud(self.screen)

        elif self.state == "gameover" and self.gameover_screen:
            self.gameover_screen.draw(self.screen)

        elif self.state == "win" and self.win_screen:
            self.win_screen.draw(self.screen)
        elif self.state == "blitz_summary" and self.time_attack:
            self.time_attack.draw_summary(self.screen)
        elif self.state == "boss_result" and self.boss_battle:
            self.boss_battle.draw_result(self.screen)

        if self.progression.shake_remaining > 0 and self.state in (
            "world", "subject_world", "question"
        ):
            strength = self.progression.shake_remaining / 0.28
            offset_x = int(math.sin(self.progression.time * 72) * 4 * strength)
            self._shake_frame.blit(self.screen, (0, 0))
            self.screen.fill((7, 7, 17))
            self.screen.blit(self._shake_frame, (offset_x, 0))
        self._draw_score_animation()
        self.progression.draw_toast(self.screen)
        if self._scene_transition_alpha > 0:
            veil = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
            veil.fill((5, 6, 18, int(self._scene_transition_alpha)))
            self.screen.blit(veil, (0, 0))

    # ── Draw the main haunted street ──────────────────────
    # ── Draw the main haunted street ──────────────────────
    def _draw_world(self):
        cam = self.camera.ix
        now = pygame.time.get_ticks()

        # Parallax sky / far / mid layers + street (all driven by the camera offset)
        self.street.draw_backdrop(
            self.screen, cam,
            before_near=lambda: self.zombie_manager.draw_upper(self.screen, cam),
        )
        self.weather.draw(self.screen)

        # Houses stay at their world position; only the camera offset is applied.
        for i, slot in self.street.visible_slots(cam):
            house = self.houses[i]
            draw_house(
                self.screen,
                house["x"] - cam, house["y"],
                house["subject"],
                hover=False,
                visited=house["visited"],
            )

        near = self._near_house
        if near is not None:
            sw.draw_door_glow(self.screen, self.houses[near]["door_rect"], cam, now)

        px = int(self.player.x) + 24 - cam
        py = int(self.player.y) + 48
        sx = int(self.player.x) - cam
        gx, gy = int(self.ghost_entity.x) - cam, int(self.ghost_entity.y)

        draw_entity_shadow(self.screen, px, int(self.player.y) + 52, near_base=near is not None, is_ghost=False)
        draw_entity_shadow(self.screen, gx + 22, gy + 58, near_base=False, is_ghost=True)

        draw_cape(
            self.screen, sx, int(self.player.y),
            self.save_manager.get_equipped_cosmetic("cape"),
            pygame.time.get_ticks() / 1000.0,
        )
        draw_cape(
            self.screen, sx, int(self.player.y),
            self.save_manager.get_equipped_cosmetic("trail"),
            pygame.time.get_ticks() / 1000.0,
        )
        draw_player(
            self.screen,
            sx, int(self.player.y),
            self.player.facing_right, self.player.frame,
            avatar=self.player.avatar,
            outfit=self.save_manager.get_equipped_cosmetic("cape"),
        )
        draw_ghost(
            self.screen, gx, gy,
            self.ghost_entity.frame, self.ghost_entity.speaking,
            avatar=self.player.avatar,
            angry=self.ghost_entity.anger_level > 0,
            happy=self.ghost_entity.happy,
        )
        draw_ghost_cosmetic(
            self.screen, gx, gy,
            self.save_manager.get_equipped_cosmetic("hat"),
            pygame.time.get_ticks() / 1000.0,
        )
        draw_foreground_mist(self.screen)
        self.zombie_manager.draw_lower(self.screen, cam)

        if near is not None:
            sw.draw_interaction_prompt(self.screen, self.houses[near]["door_rect"], cam, now, self.f_sm)

        questions_done, total_questions = self._question_progress_counts()
        draw_hud(
                    self.screen,
                    self._scoreboard_value, self.player.level,
                    "Haunted Street", self.difficulty,
                    self.f_sm, self.f_md,
                    score_pulse=self._score_pulse_timer / 650,
                    questions_done=questions_done,
                    total_questions=total_questions,
                )
        
        draw_speech_bubble(
            self.screen,
            self.ghost_entity.speech_text,
            gx, gy, self.f_sm,
        )

        for p in self.popups:
            text, pop_x, pop_y, alpha, _ = p
            draw_score_popup(self.screen, text, pop_x, pop_y, alpha, self.f_md)

        if self._tot_timer > 0:
            draw_text(
                self.screen, self._tot_text,
                SCREEN_W // 2, SCREEN_H // 2 - 60,
                self.f_lg, YELLOW, center=True,
            )

        draw_text(
            self.screen,
            "E = enter  |  P = progress  |  click difficulty badge to change  |  ESC = menu",
            SCREEN_W // 2, SCREEN_H - 18,
            self.f_sm, GREY, center=True,
        )
        self._draw_progress_button()
        if self._progress_visible:
            self._draw_progress_window()
        self._draw_difficulty_popup()

    # ── Draw the themed subject world ─────────────────────
    def _draw_subject_world(self):
        subj = self.current_subject
        theme = subj.get("world_theme", "matrix") if subj else "matrix"
        frame = self.player.frame if self.player else 0

        draw_world_background(self.screen, theme, frame)
        self.weather.draw(self.screen)

        px, py = int(self.player.x) + 24, int(self.player.y) + 48
        for index, sh in enumerate(self.sub_houses):
            locked = self._is_sub_house_locked(index)
            draw_sub_house(
                self.screen,
                sh["x"], sh["y"],
                sh["sub"],
                hover=sh["hover_rect"].collidepoint(px, py),
                visited=sh["visited"],
                theme=theme,
                locked=locked,
            )

        draw_cape(
            self.screen,
            int(self.player.x), int(self.player.y),
            self.save_manager.get_equipped_cosmetic("cape"),
            pygame.time.get_ticks() / 1000.0,
        )
        draw_cape(
            self.screen,
            int(self.player.x), int(self.player.y),
            self.save_manager.get_equipped_cosmetic("trail"),
            pygame.time.get_ticks() / 1000.0,
        )
        draw_player(
            self.screen,
            int(self.player.x), int(self.player.y),
            self.player.facing_right, self.player.frame,
            avatar=self.player.avatar,
            outfit=self.save_manager.get_equipped_cosmetic("cape"),
        )

        gx = int(self.ghost_entity.x)
        gy = int(self.ghost_entity.y)
        draw_ghost(
            self.screen, gx, gy,
            self.ghost_entity.frame, self.ghost_entity.speaking,
            avatar=self.player.avatar,
            angry=self.ghost_entity.anger_level > 0,
            happy=self.ghost_entity.happy,
        )
        draw_ghost_cosmetic(
            self.screen, gx, gy,
            self.save_manager.get_equipped_cosmetic("hat"),
            pygame.time.get_ticks() / 1000.0,
        )
        draw_speech_bubble(
            self.screen,
            self.ghost_entity.speech_text,
            gx, gy, self.f_sm,
        )

        label = subj.get("world_desc", subj["label"]) if subj else ""
        draw_world_hud_hint(
            self.screen, self.f_sm, label,
            self.difficulty, self._scoreboard_value, self.player.level,
            theme=theme,
            score_pulse=self._score_pulse_timer / 650,
        )

        for p in self.popups:
            text, pop_x, pop_y, alpha, _ = p
            draw_score_popup(self.screen, text, pop_x, pop_y, alpha, self.f_md)

        if self._tot_timer > 0:
            draw_text(
                self.screen, self._tot_text,
                SCREEN_W // 2, SCREEN_H // 2 - 60,
                self.f_lg, YELLOW, center=True,
            )

        remaining = self._fun_fact_timer
        if remaining > 0 and self._fun_fact_text:
            elapsed = self._fun_fact_total - remaining
            draw_fun_fact_popup(
                self.screen,
                self._fun_fact_text,
                elapsed,
                self.f_sm, self.f_md,
                total_ms=self._fun_fact_total,
            )
        self._draw_difficulty_popup()
# ════════════════════════════════════════════════════════════
if __name__ == "__main__":
    TrickOrThink().run()
