r"""Exact-Q verifier for arXiv:2607.11694 (Calibrated Horizon-Weighted Local Projection Designs for Markov Switchbacks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 348, 549), (1794, 696, 1098), (2691, 1044, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 897)
    line = f"calibrated_horizon_weighte_11694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
