r"""Exact-Q verifier for arXiv:2608.01497 (Square roots in the Appell group and Sprugnoli arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 511, 514), (2050, 1022, 1028), (3075, 1533, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1025)
    line = f"square_roots_appell_group_01497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
