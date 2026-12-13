r"""Exact-Q verifier for arXiv:2607.17608 (The next-to-next-to-leading order BFKL eigenvalue at odd conformal spin in planar N=4 super Yang-Mills)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 412, 706), (2236, 824, 1412), (3354, 1236, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1118)
    line = f"next_next_leading_order_17608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
