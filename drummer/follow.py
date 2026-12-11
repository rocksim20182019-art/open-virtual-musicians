"""Gera bateria alinhada à pulsação estimada a partir de um WAV."""
import math
import struct
from .listen import analyze_wav
from .midi import TPQ, create_events, varlen

def follow_wav(path, intensity=0.65, seed=7):
    analysis = analyze_wav(path)
    bpm = analysis.bpm
    period = 60.0 / bpm
    bars = min(256, max(1, math.ceil((analysis.duration_seconds - analysis.first_attack_seconds) / (4 * period))))
    events = create_events(bars=bars, bpm=bpm, intensity=intensity, seed=seed)
    shift = round(analysis.first_attack_seconds * bpm / 60 * TPQ)
    # O deslocamento preserva o silêncio antes do primeiro ataque da base.
    track = bytearray(b"\x00\xff\x51\x03" + round(60_000_000/bpm).to_bytes(3, "big"))
    prev = 0
    for tick, priority, msg in events:
        tick += shift
        track += varlen(tick - prev) + msg
        prev = tick
    track += b"\x00\xff\x2f\x00"
    midi = b"MThd" + struct.pack(">IHHH",6,0,1,TPQ) + b"MTrk" + struct.pack(">I",len(track)) + track
    return analysis, midi
