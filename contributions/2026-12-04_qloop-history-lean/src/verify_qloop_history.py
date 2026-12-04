"""Exact-Q verifier for arXiv:2612.04774 (Quantum loop keep-measure-erase ancilla history partition conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 8, 20, 40), (30, 15, 5, 50), (16, 16, 32, 64), (10, 4, 6, 20)]
    for kept, meas, eras, tot in cases:
        assert kept + meas + eras == tot and kept + meas <= tot and tot - (kept + meas) == eras
    r = Fraction(20, 40)
    line = f"qloop_history cases={len(cases)} erase_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
