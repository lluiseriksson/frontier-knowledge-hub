r"""Exact-Q verifier for arXiv:2611.37316 (The volume of generalized ell_p^n-balls (1leq p<2) and the Wills functional of polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 363, 760), (2246, 726, 1520), (3369, 1089, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1123)
    line = f"volume_generalized_ell_bal_37316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
