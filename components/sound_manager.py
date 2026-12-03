# ─────────────────────────────────────────────
#  sound_manager.py  –  synthèse audio Halloween
#
#  Stratégie :
#    1. Cherche un fichier .wav/.ogg/.mp3 dans assets/sounds/
#    2. Si absent, génère un son synthétisé riche (orgue, clavecin,
#       thérémine fantôme, grincement de porte, ricanement/sort)
#    3. Si pygame.mixer indisponible, mode silencieux sans crash
# ─────────────────────────────────────────────
import os
import math
import random
import struct
import wave
import io
import pygame

_SOUNDS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "sounds")

MASTER_VOLUME = 0.60
MUSIC_VOLUME  = 0.28
SAMPLE_RATE   = 22050
MUSIC_FADE_MS = 1500   # crossfade duration in milliseconds


# ════════════════════════════════════════════
#  Moteur de synthèse DSP léger (Python pur)
# ════════════════════════════════════════════
def _synth(frames: list[float], rate: int = SAMPLE_RATE) -> pygame.mixer.Sound:
    """Encode une liste de floats [-1, 1] en pygame.mixer.Sound (16-bit mono)."""
    data = bytearray()
    for s in frames:
        val = max(-32768, min(32767, int(s * 32767)))
        data += struct.pack("<h", val)

    wav_buf = io.BytesIO()
    with wave.open(wav_buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        wf.writeframes(bytes(data))
    wav_buf.seek(0)
    return pygame.mixer.Sound(wav_buf)


def _adsr(i: int, n: int, rate: int, a=0.01, d=0.08, s_lvl=0.6, r=0.1) -> float:
    """Enveloppe Amplitude Attack-Decay-Sustain-Release pour éviter les clics."""
    t = i / rate
    dur = n / rate
    if t < a:
        return t / max(1e-5, a)
    if t < a + d:
        return 1.0 - (1.0 - s_lvl) * ((t - a) / max(1e-5, d))
    if t > dur - r:
        return s_lvl * max(0.0, (dur - t) / max(1e-5, r))
    return s_lvl


def _organ_note(freq: float, duration: float, vol: float = 0.45,
                vibrato_hz: float = 0.0, vibrato_depth: float = 0.0,
                rate: int = SAMPLE_RATE) -> list[float]:
    """Synthèse d'orgue gothique / clavecin avec harmoniques impaires et vibrato."""
    n = int(rate * duration)
    frames = []
    phase = 0.0
    for i in range(n):
        t = i / rate
        vib = 1.0 + vibrato_depth * math.sin(2 * math.pi * vibrato_hz * t) if vibrato_hz > 0 else 1.0
        inst_freq = freq * vib
        phase += 2 * math.pi * inst_freq / rate

        # Mélange fondamentale + octave + quinte + octave supérieure (timbre orgue/clavecin)
        wave_val = (
            1.00 * math.sin(phase) +
            0.45 * math.sin(2 * phase) +
            0.30 * math.sin(3 * phase) +
            0.15 * math.sin(4 * phase)
        ) / 1.90

        env = _adsr(i, n, rate, a=0.015, d=0.10, s_lvl=0.65, r=min(0.12, duration * 0.35))
        frames.append(vol * env * wave_val)
    return frames


def _music_box_note(freq: float, duration: float, vol: float = 0.35, rate: int = SAMPLE_RATE) -> list[float]:
    """Timbre cristallin de boîte à musique ancienne (attaque nette, décroissance exponentielle)."""
    n = int(rate * duration)
    frames = []
    for i in range(n):
        t = i / rate
        decay = math.exp(-t * 4.8)
        # Harmonique métallique aiguë fugace à l'attaque
        ping = 0.35 * math.exp(-t * 35.0) * math.sin(2 * math.pi * (freq * 2.75) * t)
        body = math.sin(2 * math.pi * freq * t) + 0.25 * math.sin(2 * math.pi * (freq * 2) * t)
        frames.append(vol * (decay * body + ping))
    return frames


def _concat(*chunks: list[float]) -> list[float]:
    out = []
    for c in chunks:
        out.extend(c)
    return out


def _mix(*tracks: list[float]) -> list[float]:
    n = max(len(t) for t in tracks)
    out = [0.0] * n
    for t in tracks:
        for i, val in enumerate(t):
            out[i] += val
    return [max(-1.0, min(1.0, v)) for v in out]


# ════════════════════════════════════════════
#  Effets sonores Halloween précis
# ════════════════════════════════════════════
def _make_door_knock() -> list[float]:
    """Trois coups lourds sur une vieille porte en bois + léger grincement."""
    rate = SAMPLE_RATE
    frames = []
    # 3 coups avec résonance de bois (135 Hz -> 85 Hz)
    for k in range(3):
        burst = int(rate * 0.085)
        gap = int(rate * (0.14 if k < 2 else 0.06))
        for i in range(burst):
            t = i / rate
            env = math.exp(-t * 42.0)
            freq = 145.0 - 60.0 * (i / burst)
            wood = math.sin(2 * math.pi * freq * t) + 0.4 * math.sin(2 * math.pi * (freq * 2.1) * t)
            impact = (random.random() * 2 - 1) * math.exp(-t * 90.0) * 0.5
            frames.append(max(-1.0, min(1.0, 0.75 * env * wood + impact)))
        frames.extend([0.0] * gap)

    # Petit grincement sinistre juste après les coups
    creak_n = int(rate * 0.18)
    phase = 0.0
    for i in range(creak_n):
        t = i / rate
        env = math.sin(math.pi * (i / creak_n)) * 0.22
        f = 520.0 + 180.0 * math.sin(2 * math.pi * 18 * t) + (i / creak_n) * 140.0
        phase += 2 * math.pi * f / rate
        # Onde légèrement saturée pour l'effet bois qui frotte
        s = math.tanh(2.5 * math.sin(phase))
        frames.append(env * s)

    return frames


def _make_correct() -> list[float]:
    """'Treat !' : Arpège mystique et joyeux en Ré mineur -> Ré majeur (picarde)."""
    n1 = _music_box_note(587.33, 0.14, vol=0.45)  # D5
    n2 = _music_box_note(698.46, 0.14, vol=0.45)  # F5
    n3 = _music_box_note(880.00, 0.14, vol=0.48)  # A5
    n4 = _music_box_note(1174.66, 0.35, vol=0.55) # D6
    chord_shine = [0.0] * int(SAMPLE_RATE * 0.28) + _organ_note(739.99, 0.42, vol=0.25, vibrato_hz=6.0, vibrato_depth=0.01)  # F#5 magique
    return _mix(_concat(n1, n2, n3, n4), chord_shine)


def _make_wrong() -> list[float]:
    """'Trick !' : Accord d'orgue dissonant (triton du diable) + descente sinistre."""
    rate = SAMPLE_RATE
    dur = 0.55
    n = int(rate * dur)
    frames = []
    p1 = p2 = p3 = 0.0
    for i in range(n):
        pct = i / n
        env = _adsr(i, n, rate, a=0.02, d=0.15, s_lvl=0.7, r=0.20)
        # Triton (D3 = 146.8 Hz et G#3 = 207.6 Hz) qui s'affaisse vers le grave
        drop = 1.0 - 0.35 * (pct ** 1.5)
        f1 = 146.83 * drop
        f2 = 207.65 * drop
        f3 = 293.66 * drop
        p1 += 2 * math.pi * f1 / rate
        p2 += 2 * math.pi * f2 / rate
        p3 += 2 * math.pi * f3 / rate
        raw = math.tanh(1.8 * (math.sin(p1) + 0.8 * math.sin(p2) + 0.5 * math.sin(p3)))
        frames.append(0.45 * env * raw)
    return frames


def _make_hint() -> list[float]:
    """Murmure cristallin de l'agent IA (double carillon éthéré)."""
    c1 = _music_box_note(1046.50, 0.22, vol=0.35)  # C6
    c2 = [0.0] * int(SAMPLE_RATE * 0.09) + _music_box_note(1567.98, 0.32, vol=0.38)  # G6
    return _mix(c1, c2)


def _make_level_up() -> list[float]:
    """Fanfare gothique victorieuse (orgue + cloches)."""
    lead = _concat(
        _organ_note(293.66, 0.12, vol=0.42),  # D4
        _organ_note(349.23, 0.12, vol=0.42),  # F4
        _organ_note(440.00, 0.12, vol=0.45),  # A4
        _organ_note(587.33, 0.45, vol=0.52, vibrato_hz=5.5, vibrato_depth=0.012),  # D5
    )
    bells = [0.0] * int(SAMPLE_RATE * 0.36) + _music_box_note(1174.66, 0.50, vol=0.45)
    return _mix(lead, bells)


def _make_ghost_appear() -> list[float]:
    """Thérémine spectral avec vibrato lent et balayage ascendant/descendant."""
    rate = SAMPLE_RATE
    dur = 0.65
    n = int(rate * dur)
    frames = []
    phase = 0.0
    for i in range(n):
        t = i / rate
        pct = i / n
        env = math.sin(math.pi * pct) ** 1.3
        # Courbe en arche typique d'un "Ooooooh" de fantôme + vibrato 7 Hz
        base_f = 340.0 + 380.0 * math.sin(math.pi * pct)
        vib = 1.0 + 0.045 * math.sin(2 * math.pi * 7.5 * t)
        phase += 2 * math.pi * (base_f * vib) / rate
        s = math.sin(phase) + 0.18 * math.sin(2 * phase)
        frames.append(0.38 * env * s)
    return frames


def _make_menu_click() -> list[float]:
    """Clic osseux / mécanique net."""
    return _music_box_note(784.0, 0.07, vol=0.32)


def _make_footstep() -> list[float]:
    """Pas léger sur les feuilles mortes / pavés."""
    rate = SAMPLE_RATE
    n = int(rate * 0.075)
    frames = []
    prev = 0.0
    for i in range(n):
        t = i / rate
        env = math.exp(-t * 55.0)
        # Bruit filtré passe-bas + léger craquement de feuille
        white = random.random() * 2 - 1
        low = 0.7 * prev + 0.3 * white
        prev = low
        crunch = 0.35 * white if (i % 17 == 0) else 0.0
        frames.append(0.32 * env * (low + crunch))
    return frames


# ── Musique de fond : Boîte à musique hantée en Ré mineur harmonique ──
def _make_bg_music(rate: int = SAMPLE_RATE, duration: float = 8.0) -> list[float]:
    """
    Boucle musicale d'Halloween (valse lente / boîte à musique gothique en Ré mineur) :
    Mélodie aiguë cristalline + basse d'orgue grave.
    """
    # Temps par croche = 0.25s (32 croches = 8.0s exactement)
    step = 0.25
    # Notes (fréquence Hz, durée en croches)
    # D5=587.33, E5=659.25, F5=698.46, G5=783.99, A5=880.00, Bb5=932.33, C#6=1108.73, D6=1174.66
    melody_seq = [
        (587.33, 1), (880.00, 1), (932.33, 1), (880.00, 1),   # D5 A5 Bb5 A5
        (698.46, 1), (880.00, 1), (659.25, 2),                # F5 A5 E5...
        (587.33, 1), (698.46, 1), (880.00, 1), (1174.66, 1),  # D5 F5 A5 D6
        (1108.73, 1.5), (880.00, 0.5), (880.00, 2),           # C#6 A5 A5... (sensible mineure harmonique!)

        (932.33, 1), (783.99, 1), (698.46, 1), (659.25, 1),   # Bb5 G5 F5 E5
        (587.33, 1), (698.46, 1), (659.25, 2),                # D5 F5 E5...
        (440.00, 1), (554.37, 1), (659.25, 1), (880.00, 1),   # A4 C#5 E5 A5
        (698.46, 1), (659.25, 1), (587.33, 2),                # F5 E5 D5...
    ]

    # Basse grave (D3=146.83, Bb2=116.54, G2=98.00, A2=110.00)
    bass_seq = [
        (146.83, 4), (146.83, 4),
        (146.83, 4), (110.00, 4),
        (116.54, 4), (98.00,  4),
        (110.00, 4), (146.83, 4),
    ]

    melody_track = []
    for freq, beats in melody_seq:
        melody_track.extend(_music_box_note(freq, beats * step, vol=0.22, rate=rate))

    bass_track = []
    for freq, beats in bass_seq:
        bass_track.extend(_organ_note(freq, beats * step, vol=0.16, rate=rate))

    mixed = _mix(melody_track, bass_track)
    target = int(rate * duration)
    if len(mixed) < target:
        mixed.extend([0.0] * (target - len(mixed)))
    return mixed[:target]


# ════════════════════════════════════════════
#  SoundManager
# ════════════════════════════════════════════
class SoundManager:
    """
    Charge (ou génère) les sons et expose des méthodes play_*().
    Instancier après pygame.init().
    """

    def __init__(self):
        self._ok = False
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=SAMPLE_RATE, size=-16, channels=1, buffer=512)
            self._ok = True
        except Exception as e:
            print(f"[SoundManager] mixer indisponible : {e}")
            return

        self._sounds: dict[str, pygame.mixer.Sound] = {}
        self._load_all()

        # ── Music system (multi-track with crossfade) ──────
        # intro            : menus (intro.mp3)
        # entering_house    : inside a haunted house (Entering_house.mp3)
        # bg_music          : the 10-house street (synthesized loop)
        try:
            pygame.mixer.set_num_channels(12)
        except Exception:
            pass
        self._music_channels = (pygame.mixer.Channel(10), pygame.mixer.Channel(11))
        # Keep both music channels busy with silence so one-shot SFX
        # can never steal them.
        self._silence = _synth([0.0, 0.0])
        for ch in self._music_channels:
            ch.play(self._silence, loops=-1)
        self._music_tracks: dict[str, pygame.mixer.Sound] = {}
        self._music_holder: dict[pygame.mixer.Channel, str] = {}
        self._music_vols: dict[str, float] = {}
        self._music_active = None
        self._load_music_tracks()

    # ── Music loading ─────────────────────────
    def _load_music_tracks(self):
        # Synth background loop for the street
        try:
            self._music_tracks["bg_music"] = _synth(_make_bg_music())
        except Exception as e:
            print(f"[SoundManager] échec synthèse musique de fond : {e}")

        # File-based tracks (mp3/ogg/wav)
        for key in ("intro", "entering_house"):
            path = self._find_music_file(key)
            if not path:
                print(f"[SoundManager] fichier musique '{key}' introuvable")
                continue
            try:
                self._music_tracks[key] = pygame.mixer.Sound(path)
            except Exception as e:
                print(f"[SoundManager] échec chargement '{path}' : {e}")

    def _find_music_file(self, key: str):
        """Case-insensitive lookup of a music file by stem (spaces <-> underscores)."""
        if not os.path.isdir(_SOUNDS_DIR):
            return None
        wanted = key.lower()
        for fn in sorted(os.listdir(_SOUNDS_DIR)):
            stem, ext = os.path.splitext(fn)
            if (
                ext.lower() in (".mp3", ".ogg", ".wav")
                and stem.lower().replace(" ", "_") == wanted
            ):
                return os.path.join(_SOUNDS_DIR, fn)
        return None

    # ── Chargement ───────────────────────────
    def _load_all(self):
        catalogue = {
            "door_knock"   : _make_door_knock,
            "correct"      : _make_correct,
            "wrong"        : _make_wrong,
            "hint"         : _make_hint,
            "level_up"     : _make_level_up,
            "ghost_appear" : _make_ghost_appear,
            "menu_click"   : _make_menu_click,
            "footstep"     : _make_footstep,
        }
        for name, factory in catalogue.items():
            loaded = self._try_load_file(name)
            if loaded:
                self._sounds[name] = loaded
            else:
                try:
                    frames = factory()
                    snd    = _synth(frames)
                    snd.set_volume(MUSIC_VOLUME if name == "bg_music" else MASTER_VOLUME)
                    self._sounds[name] = snd
                except Exception as e:
                    print(f"[SoundManager] échec synthèse '{name}': {e}")

    def _try_load_file(self, name: str):
        for ext in (".wav", ".ogg", ".mp3"):
            path = os.path.join(_SOUNDS_DIR, name + ext)
            if os.path.isfile(path):
                try:
                    snd = pygame.mixer.Sound(path)
                    snd.set_volume(MUSIC_VOLUME if name == "bg_music" else MASTER_VOLUME)
                    return snd
                except Exception:
                    pass
        return None

    def _play(self, name: str):
        if not self._ok:
            return
        snd = self._sounds.get(name)
        if snd:
            snd.play()

    # ── API publique ─────────────────────────
    def play_door_knock(self):   self._play("door_knock")
    def play_correct(self):      self._play("correct")
    def play_wrong(self):        self._play("wrong")
    def play_hint(self):         self._play("hint")
    def play_level_up(self):     self._play("level_up")
    def play_ghost_appear(self): self._play("ghost_appear")
    def play_menu_click(self):   self._play("menu_click")
    def play_footstep(self):     self._play("footstep")

    # ── Musique (crossfade) ───────────────────
    def _switch_music(self, key):
        """Activate a music track; the previous one fades out, the new one fades in."""
        if not self._ok or self._music_active == key:
            return
        self._music_active = key
        if key is None or key not in self._music_tracks:
            return  # everything just fades out
        # Pick a channel: prefer one that is free (its track already silent)
        chosen = None
        for ch in self._music_channels:
            holder = self._music_holder.get(ch)
            if holder is None or self._music_vols.get(holder, 0.0) <= 0.01:
                chosen = ch
                break
        if chosen is None:
            chosen = self._music_channels[0]
            old = self._music_holder.get(chosen)
            if old:
                self._music_vols[old] = 0.0
        chosen.stop()
        chosen.play(self._music_tracks[key], loops=-1)
        self._music_vols[key] = 0.0
        self._music_holder[chosen] = key

    def update(self, dt_ms: float):
        """Volume ramps for the music crossfade. Call once per frame."""
        if not self._ok:
            return
        step = max(0.0, dt_ms) / MUSIC_FADE_MS
        for ch in list(self._music_holder.keys()):
            key = self._music_holder.get(ch)
            if key is None:
                continue
            cur = self._music_vols.get(key, 0.0)
            target = MUSIC_VOLUME if key == self._music_active else 0.0
            if cur < target:
                cur = min(target, cur + step)
            elif cur > target:
                cur = max(target, cur - step)
            self._music_vols[key] = cur
            ch.set_volume(cur)
            if cur <= 0.0 and target <= 0.0:
                # Track fully faded out: release the channel
                ch.stop()
                ch.play(self._silence, loops=-1)
                self._music_holder.pop(ch, None)

    def play_intro(self):
        """intro.mp3 – main menu / hero choice / difficulty menus."""
        self._switch_music("intro")

    def play_entering_house(self):
        """Entering_house.mp3 – inside a haunted house (action & horror)."""
        self._switch_music("entering_house")

    def start_music(self):
        """Boucle synthétisée de fond – la rue des 10 maisons."""
        self._switch_music("bg_music")

    def stop_music(self):
        self._switch_music(None)

    def set_master_volume(self, vol: float):
        global MASTER_VOLUME
        MASTER_VOLUME = max(0.0, min(1.0, vol))
        for name, snd in self._sounds.items():
            snd.set_volume(MASTER_VOLUME)

    def set_music_volume(self, vol: float):
        global MUSIC_VOLUME
        MUSIC_VOLUME = max(0.0, min(1.0, vol))
        # Music channel volumes adapt automatically in update().