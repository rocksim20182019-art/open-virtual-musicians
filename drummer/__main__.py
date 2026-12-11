"""Execução: python3 -m drummer --output bateria.mid"""
import argparse
from pathlib import Path
from .midi import make_midi

def main():
    parser = argparse.ArgumentParser(description="Primeiro baterista MIDI — Open Virtual Musicians")
    parser.add_argument("--output", default="bateria_demo.mid")
    parser.add_argument("--bars", type=int, default=4)
    parser.add_argument("--bpm", type=int, default=92)
    parser.add_argument("--intensity", type=float, default=0.65)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--quantized", action="store_true", help="Sem microvariação temporal")
    args = parser.parse_args()
    data = make_midi(args.bars, args.bpm, args.intensity, args.seed, not args.quantized)
    path = Path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    print("MIDI criado: {} ({} bytes; {} BPM; {} compassos)".format(path, len(data), args.bpm, args.bars))

if __name__ == "__main__":
    main()
