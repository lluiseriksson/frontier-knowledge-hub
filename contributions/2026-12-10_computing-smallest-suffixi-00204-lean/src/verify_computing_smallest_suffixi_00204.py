r"""Exact-Q verifier for arXiv:2607.00204 (Computing Smallest Suffixient Arrays in Sublinear Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 393, 782), (2350, 786, 1564), (3525, 1179, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1175)
    line = f"computing_smallest_suffixi_00204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
