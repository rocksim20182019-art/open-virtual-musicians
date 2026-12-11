"""Análise elementar de intensidade (RMS) por trechos de WAV PCM 16-bit."""
from array import array
from dataclasses import dataclass
import math
import sys
import wave

@dataclass
class DynamicsWindow:
    start_seconds: float
    end_seconds: float
    rms: float
    level: str

def analyze_dynamics(path, window_seconds=1.0):
    """Devolve nível relativo (silêncio/suave/médio/forte) por janela.
    
    Não mede intenção musical nem reconhece instrumentos; é só intensidade RMS.
    """
    if window_seconds <= 0:
        raise ValueError("window_seconds precisa ser positivo")
    windows = []
    with wave.open(str(path), "rb") as wav:
        rate = wav.getframerate()
        channels = wav.getnchannels()
        if wav.getcomptype() != "NONE" or wav.getsampwidth() != 2 or channels not in (1, 2):
            raise ValueError("Use WAV PCM 16-bit mono ou estéreo.")
        size = max(1, round(rate * window_seconds))
        pos = 0
        while True:
            data = wav.readframes(size)
            if not data:
                break
            values = array("h")
            values.frombytes(data)
            if sys.byteorder != "little":
                values.byteswap()
            rms = math.sqrt(sum(v * v for v in values) / len(values)) / 32768
            n = len(values) // channels
            windows.append(DynamicsWindow(pos / rate, (pos+n) / rate, rms, ""))
            pos += n
    peak = max((w.rms for w in windows), default=0)
    for w in windows:
        relative = w.rms / peak if peak else 0
        w.level = ("silêncio" if w.rms < 0.002 or relative < 0.05 else
                   "suave" if relative < 0.35 else
                   "médio" if relative < 0.75 else "forte")
    return windows
