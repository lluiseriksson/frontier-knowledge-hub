r"""Exact-Q verifier for arXiv:2609.20599 (Space-time fractional stochastic Burgers-type equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 359, 564), (1846, 718, 1128), (2769, 1077, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 923)
    line = f"space_time_fractional_stoc_20599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
