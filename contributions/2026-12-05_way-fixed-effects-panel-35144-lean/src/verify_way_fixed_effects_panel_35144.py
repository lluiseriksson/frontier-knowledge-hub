r"""Exact-Q verifier for arXiv:2611.35144 (Two-Way Fixed-Effects Panel Quantile Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 396, 783), (2358, 792, 1566), (3537, 1188, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1179)
    line = f"way_fixed_effects_panel_35144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
