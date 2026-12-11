import math
from pathlib import Path
import struct
import tempfile
import unittest
import wave
from drummer.dynamics import analyze_dynamics

class TestDynamics(unittest.TestCase):
    def make_wav(self, path, amplitudes):
        rate = 8000
        samples = []
        for amp in amplitudes:
            samples.extend(round(amp * math.sin(2*math.pi*220*i/rate)) for i in range(rate))
        with wave.open(str(path), "wb") as wav:
            wav.setnchannels(1)
            wav.setsampwidth(2)
            wav.setframerate(rate)
            wav.writeframes(struct.pack("<{}h".format(len(samples)), *samples))

    def test_dynamic_sections(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / "test.wav"
            self.make_wav(p, [0, 2200, 9000, 23000])
            windows = analyze_dynamics(p)
            self.assertEqual([w.level for w in windows],
                             ["silêncio", "suave", "médio", "forte"])
            self.assertEqual(len(windows), 4)
            self.assertAlmostEqual(windows[-1].end_seconds, 4.0)

    def test_invalid_window(self):
        with self.assertRaises(ValueError):
            analyze_dynamics("unused.wav", window_seconds=0)

if __name__ == "__main__":
    unittest.main()
