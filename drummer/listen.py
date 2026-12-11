"""Leitor WAV PCM 16-bit e estimador inicial de pulsação (sem bibliotecas extras).

Limitações: estimativa para bases de pulso claro e andamento aproximadamente constante.
Não reconhece instrumentos, acordes, forma musical ou intenção artística.
"""
from array import array
from dataclasses import dataclass
import math
import sys
import wave

@dataclass
class PulseAnalysis:
    bpm: float
    first_attack_seconds: float
    duration_seconds: float
    attack_seconds: list
    strength: float

def analyze_wav(path):
    with wave.open(str(path), "rb") as wav:
        rate, channels = wav.getframerate(), wav.getnchannels()
        if wav.getcomptype() != "NONE" or wav.getsampwidth() != 2 or channels not in (1, 2):
            raise ValueError("Use WAV PCM 16-bit, mono ou estéreo (sem compressão).")
        frames = wav.getnframes()
        if frames / rate < 2:
            raise ValueError("Forneça ao menos 2 segundos de áudio.")
        hop = max(1, rate // 100)   # janelas de cerca de 10 ms
        energies = []
        while True:
            buf = wav.readframes(hop)
            if not buf:
                break
            samples = array("h")
            samples.frombytes(buf)
            if sys.byteorder != "little":
                samples.byteswap()
            energies.append(math.sqrt(sum(s * s for s in samples) / len(samples)) / 32768.0)
    if not energies or max(energies) < 0.002:
        raise ValueError("Áudio silencioso ou com volume insuficiente.")
    # Diferencial de energia em relação ao nível local.
    smooth = []
    running = 0.0
    for e in energies:
        running = 0.85 * running + 0.15 * e
        smooth.append(running)
    novelty = [max(0.0, energies[i] - smooth[i - 1]) for i in range(1, len(energies))]
    novelty.insert(0, 0.0)
    maximum = max(novelty)
    if maximum < 0.002:
        raise ValueError("Não foram encontrados ataques rítmicos suficientes.")
    # Detecta picos, mantendo pelo menos 110 ms de separação.
    candidates = []
    threshold = max(0.003, maximum * 0.22)
    for i in range(1, len(novelty) - 1):
        if novelty[i] > threshold and novelty[i] >= novelty[i-1] and novelty[i] >= novelty[i+1]:
            if candidates and i - candidates[-1] < 11:
                if novelty[i] > novelty[candidates[-1]]:
                    candidates[-1] = i
            else:
                candidates.append(i)
    if len(candidates) < 4:
        raise ValueError("Poucos ataques detectados: experimente uma base com pulso mais claro.")
    # Procura períodos repetidos, respeitando tempos plausíveis de 60 a 180 BPM.
    # Cada ataque vota em intervalos entre ataques próximos; evita pressupor a métrica.
    histogram = [0.0] * 181
    for idx, a in enumerate(candidates):
        for b in candidates[idx+1:idx+10]:
            seconds = (b - a) * hop / rate
            if seconds > 2.1:
                break
            for multiple in (1, 2, 3):
                bpm = 60.0 * multiple / seconds
                if 60 <= bpm <= 180:
                    nearest = round(bpm)
                    histogram[nearest] += (novelty[a] * novelty[b]) / multiple
    best = max(range(60, 181), key=lambda bpm: histogram[bpm-1] + histogram[bpm] + histogram[min(180,bpm+1)])
    confidence = histogram[best] / max(1e-12, sum(histogram[60:]))
    return PulseAnalysis(float(best), candidates[0] * hop / rate, frames / rate,
                         [i * hop / rate for i in candidates], confidence)
