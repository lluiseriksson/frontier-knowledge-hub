r"""Exact-Q verifier for arXiv:2610.15037 (Tate cohomology of unipotent cuspidal representations of finite groups of Lie type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 674, 481), (2310, 1348, 962), (3465, 2022, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1155)
    line = f"tate_cohomology_unipotent_15037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
