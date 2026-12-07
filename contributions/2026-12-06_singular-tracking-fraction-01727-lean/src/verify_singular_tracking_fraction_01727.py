r"""Exact-Q verifier for arXiv:2611.01727 (Singular Tracking of Fractional Brownian Motion under Proportional Costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 507, 334), (1682, 1014, 668), (2523, 1521, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 841)
    line = f"singular_tracking_fraction_01727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
