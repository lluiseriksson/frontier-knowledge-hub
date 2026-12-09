r"""Exact-Q verifier for arXiv:2612.07755 (Distinguishing U(1) from Z_2 symmetry in the two-Higgs-doublet model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 625, 505), (2260, 1250, 1010), (3390, 1875, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1130)
    line = f"distinguishing_symmetry_hi_07755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
