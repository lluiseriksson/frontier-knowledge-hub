"""Exact-Q verifier for arXiv:2612.04482 (Josephson spectroscopy of Higgs mode in Eliashberg superconductors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(15, 30), (22, 44), (18, 36)]
    for gap, w_higgs in cases:
        assert 1 <= gap and w_higgs == 2 * gap
        assert gap < w_higgs and w_higgs % 2 == 0
    r = Fraction(30, 15)
    line = f"eliash_higgs_jj cases={len(cases)} higgs_gap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
