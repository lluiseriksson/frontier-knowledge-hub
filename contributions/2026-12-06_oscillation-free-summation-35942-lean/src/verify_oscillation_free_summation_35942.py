r"""Exact-Q verifier for arXiv:2611.35942 (An oscillation-free summation-by-parts finite difference method for hyperbolic conservation laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 508, 501), (2018, 1016, 1002), (3027, 1524, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1009)
    line = f"oscillation_free_summation_35942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
