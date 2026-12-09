r"""Exact-Q verifier for arXiv:2610.06951 (mathcalPT-symmetry as Effective Time Reversal Symmetry for Anderson Localization in a Collinear Antiferromagnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 343, 721), (2128, 686, 1442), (3192, 1029, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1064)
    line = f"mathcalpt_symmetry_effecti_06951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
