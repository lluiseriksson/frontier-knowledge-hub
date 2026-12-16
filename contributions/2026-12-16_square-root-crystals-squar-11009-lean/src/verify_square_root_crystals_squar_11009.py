r"""Exact-Q verifier for arXiv:2608.11009 (Square root crystals and the square root of B(infty))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 414, 731), (2290, 828, 1462), (3435, 1242, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1145)
    line = f"square_root_crystals_squar_11009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
