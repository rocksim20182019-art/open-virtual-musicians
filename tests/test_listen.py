import math
from pathlib import Path
import struct
import tempfile
import unittest
import wave
from drummer.listen import analyze_wav
from drummer.follow import follow_wav

class TestAudioAnalysis(unittest.TestCase):
    def write_click(self, name, bpm=100, seconds=9, offset=0.2):
        rate = 8000
        samples = [0] * int(rate * seconds)
        t = offset
        while t < seconds:
            start = round(t * rate)
            for j in range(100):
                if start+j < len(samples):
                    samples[start+j] = round(16000 * (1-j/100))
            t += 60/bpm
        with wave.open(str(name),"wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(rate)
            w.writeframes(struct.pack("<{}h".format(len(samples)),*samples))

    def test_click_track_and_midi(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td)/"click.wav"
            self.write_click(path)
            analysis, midi = follow_wav(path)
            self.assertTrue(98 <= analysis.bpm <= 102, analysis.bpm)
            self.assertAlmostEqual(analysis.first_attack_seconds, 0.2, delta=0.04)
            self.assertGreaterEqual(len(analysis.attack_seconds), 8)
            self.assertTrue(midi.startswith(b"MThd"))
            self.assertTrue(midi.endswith(b"\x00\xff\x2f\x00"))

    def test_silence_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td)/"silent.wav"
            with wave.open(str(path),"wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000)
                w.writeframes(b"\x00\x00"*24000)
            with self.assertRaises(ValueError):
                analyze_wav(path)

if __name__ == "__main__":
    unittest.main()
