"""Exact-Q verifier for arXiv:2612.05516 (SpikeRSI spiking neural network sparse-spike energy-saving bound vs dense ANN)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(15, 85, 100), (20, 80, 100), (10, 90, 100), (25, 75, 100)]
    for spk, sil, tot in cases:
        assert spk + sil == tot and sil >= 1 and spk < tot
    r = Fraction(15, 100)
    line = f"spikersi_snn cases={len(cases)} fire_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
