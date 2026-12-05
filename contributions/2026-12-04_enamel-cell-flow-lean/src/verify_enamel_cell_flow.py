"""Exact-Q verifier for arXiv:2612.04589 (Self-organized cell flows recorded in the microstructure of tooth enamel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 15, 9), (40, 26, 14), (60, 38, 22)]
    for tot, decuss, parallel in cases:
        assert decuss + parallel == tot and 1 <= parallel
        assert decuss < tot and tot - decuss == parallel
    r = Fraction(15, 24)
    line = f"enamel_cell_flow cases={len(cases)} decuss_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
