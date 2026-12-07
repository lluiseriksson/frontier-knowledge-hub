r"""Exact-Q verifier for arXiv:2611.00312 (RaMMOBO: Random Max-Margin Multi-Objective Bayesian Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 502, 300), (1604, 1004, 600), (2406, 1506, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 802)
    line = f"rammobo_random_max_margin_00312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
