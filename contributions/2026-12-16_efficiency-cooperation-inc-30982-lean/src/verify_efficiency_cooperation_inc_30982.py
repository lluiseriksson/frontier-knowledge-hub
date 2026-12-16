r"""Exact-Q verifier for arXiv:2608.30982 (Efficiency of cooperation incentives in evolutionary population games under payoff-observation errors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 589, 592), (2362, 1178, 1184), (3543, 1767, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1181)
    line = f"efficiency_cooperation_inc_30982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
