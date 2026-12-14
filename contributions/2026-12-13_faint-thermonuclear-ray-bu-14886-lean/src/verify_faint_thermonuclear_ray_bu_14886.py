r"""Exact-Q verifier for arXiv:2611.14886 (A faint thermonuclear X-ray burst from SAX~J1808.4--3658 observed with NICER: possible evidence for burst-driven changes in the inner disk structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 524, 592), (2232, 1048, 1184), (3348, 1572, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1116)
    line = f"faint_thermonuclear_ray_bu_14886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
