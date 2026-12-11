import unittest
from drummer.midi import create_events, make_midi, varlen

class TestDrummer(unittest.TestCase):
    def test_midi_header(self):
        data = make_midi()
        self.assertTrue(data.startswith(b"MThd"))
        self.assertIn(b"MTrk", data)
        self.assertTrue(data.endswith(b"\x00\xff\x2f\x00"))

    def test_deterministic(self):
        self.assertEqual(make_midi(seed=12), make_midi(seed=12))
        self.assertNotEqual(make_midi(seed=12), make_midi(seed=13))

    def test_variation(self):
        self.assertNotEqual(create_events(humanize=True), create_events(humanize=False))

    def test_validation(self):
        for kwargs in ({"bpm": 0}, {"bars": 0}, {"intensity": 2}):
            with self.assertRaises(ValueError):
                make_midi(**kwargs)

    def test_swing(self):
        self.assertNotEqual(make_midi(humanize=False, swing=0.0), make_midi(humanize=False, swing=0.16))
        with self.assertRaises(ValueError):
            make_midi(swing=0.5)

    def test_varlen(self):
        self.assertEqual(varlen(0), bytes([0]))
        self.assertEqual(varlen(128), bytes([0x81, 0]))

if __name__ == "__main__":
    unittest.main()
