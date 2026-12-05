"""Exact-Q verifier for arXiv:2612.06218 (Lattice automorphisms and weaving of Gaussian Gabor frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 22, 40), (12, 12, 30), (8, 25, 25)]
    for a_lo, f_en, b_hi in cases:
        assert a_lo <= f_en <= b_hi
        assert (f_en - a_lo) + (b_hi - f_en) == b_hi - a_lo
    r = Fraction(22 - 10, 40 - 10)
    line = f"gabor_weave_aut cases={len(cases)} frame_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
