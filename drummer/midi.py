"""Gerador MIDI tipo 0 sem dependências externas (Python >= 3.8)."""
import random
import struct

TPQ = 480
DRUM_CHANNEL = 9
NOTES = {"kick": 36, "snare": 38, "closed_hat": 42, "open_hat": 46, "low_tom": 45, "mid_tom": 47, "high_tom": 50, "crash": 49}

def varlen(value):
    if value < 0:
        raise ValueError("Valor MIDI negativo")
    digits = [value & 0x7f]
    value >>= 7
    while value:
        digits.insert(0, 0x80 | (value & 0x7f))
        value >>= 7
    return bytes(digits)

def create_events(bars=4, bpm=92, intensity=0.65, seed=7, humanize=True, swing=0.0):
    if not 1 <= bars <= 256 or not 30 <= bpm <= 300 or not 0 <= intensity <= 1 or not 0 <= swing <= 0.4:
        raise ValueError("bars 1..256; bpm 30..300; intensity 0..1; swing 0..0.4")
    rng = random.Random(seed)
    events = []
    def hit(tick, note, velocity, duration=65):
        jitter = rng.randint(-9, 9) if humanize and tick > 0 else 0
        vel_jitter = rng.randint(-7, 7) if humanize else 0
        start = max(0, tick + jitter)
        vel = max(1, min(127, round(velocity + vel_jitter)))
        events.append((start, 1, bytes([0x99, note, vel])))
        events.append((start + duration, 0, bytes([0x89, note, 0])))
    for bar in range(bars):
        base = bar * 4 * TPQ
        for beat in (0, 2):
            hit(base + beat * TPQ, NOTES["kick"], 88 + intensity * 24)
        if intensity > 0.78:
            hit(base + int(2.5 * TPQ), NOTES["kick"], 70)
        for beat in (1, 3):
            hit(base + beat * TPQ, NOTES["snare"], 78 + intensity * 29)
        for step in range(8):
            vel = 56 + intensity * 20 + (11 if step % 2 == 0 else -6)
            hit(base + step * (TPQ // 2) + (round(TPQ * swing) if step % 2 else 0), NOTES["closed_hat"], vel, duration=42)
        if bar == bars - 1 and bars > 1:
            hit(base + 3 * TPQ + TPQ // 2, NOTES["high_tom"], 78)
            hit(base + 3 * TPQ + 3 * TPQ // 4, NOTES["mid_tom"], 85)
    return sorted(events, key=lambda item: (item[0], item[1]))

def make_midi(bars=4, bpm=92, intensity=0.65, seed=7, humanize=True, swing=0.0):
    events = create_events(bars, bpm, intensity, seed, humanize, swing)
    tempo = round(60_000_000 / bpm)
    track = bytearray()
    track += bytes([0, 255, 81, 3]) + tempo.to_bytes(3, "big")
    previous = 0
    for tick, _, message in events:
        track += varlen(tick - previous) + message
        previous = tick
    track += b"\x00\xff\x2f\x00"
    return b"MThd" + struct.pack(">IHHH", 6, 0, 1, TPQ) + b"MTrk" + struct.pack(">I", len(track)) + track
