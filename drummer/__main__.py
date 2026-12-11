"""CLI do primeiro baterista — Open Virtual Musicians."""
import argparse
from pathlib import Path
from .midi import make_midi

def main():
    parser = argparse.ArgumentParser(description="Baterista MIDI Open Virtual Musicians")
    parser.add_argument("--output", default="bateria_demo.mid")
    parser.add_argument("--wav", help="Base WAV PCM 16-bit (mono/estéreo), tempo aproximadamente constante")
    parser.add_argument("--bars", type=int, default=4)
    parser.add_argument("--bpm", type=int, default=92)
    parser.add_argument("--intensity", type=float, default=0.65)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--swing", type=float, default=0.0, help="Atraso nos contratempos do chimbal: 0.0 a 0.4 (modo manual)")
    parser.add_argument("--quantized", action="store_true", help="Sem microvariação temporal no modo manual")
    args = parser.parse_args()
    if args.wav:
        from .follow import follow_wav
        analysis, data = follow_wav(args.wav, args.intensity, args.seed)
        print("Analise preliminar: {:.0f} BPM; primeiro ataque: {:.2f}s; {} ataques identificados".format(
            analysis.bpm, analysis.first_attack_seconds, len(analysis.attack_seconds)))
        print("ATENCAO: estimativa automatica; confira o andamento e o alinhamento no DAW.")
        from .dynamics import analyze_dynamics
        levels = analyze_dynamics(args.wav)
        print("Dinamica por trechos (intensidade relativa ao maior trecho):")
        for part in levels:
            print("  {:.1f}-{:.1f}s: {}".format(part.start_seconds, part.end_seconds, part.level))
    else:
        data = make_midi(args.bars, args.bpm, args.intensity, args.seed, not args.quantized, args.swing)
    path = Path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    print("Arquivo MIDI criado: {} ({} bytes)".format(path, len(data)))

if __name__ == "__main__":
    main()
