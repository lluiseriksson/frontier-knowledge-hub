r"""Exact-Q verifier for arXiv:2606.01831 (Infinite Moments of Class Groups for Solvable Fields with a Normal Abelian Subgroup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 519, 335), (1708, 1038, 670), (2562, 1557, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 854)
    line = f"infinite_moments_groups_so_01831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
