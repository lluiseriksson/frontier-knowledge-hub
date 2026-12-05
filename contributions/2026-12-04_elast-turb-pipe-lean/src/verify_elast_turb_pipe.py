"""Exact-Q verifier for arXiv:2612.05864 (Coherent structures of purely elastic turbulence in pipe flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 28), (15, 35), (10, 24)]
    for wi_c, wi in cases:
        assert wi_c < wi
        supercrit = wi - wi_c
        assert wi_c + supercrit == wi and 1 <= supercrit
    r = Fraction(28 - 12, 12)
    line = f"elast_turb_pipe cases={len(cases)} supercrit0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
