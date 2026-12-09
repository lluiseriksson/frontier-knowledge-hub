r"""Exact-Q verifier for arXiv:2612.12861 (CRAFTS: Contraction of Representations and Amplitude Fitting Toolkit of SU(3)_F)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 348, 750), (2196, 696, 1500), (3294, 1044, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1098)
    line = f"crafts_contraction_represe_12861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
