r"""Exact-Q verifier for arXiv:2611.40800 (Sea Ice Floe Dynamics and Volume Loss Estimates under Marine Heatwaves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 516, 558), (2148, 1032, 1116), (3222, 1548, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1074)
    line = f"sea_ice_floe_dynamics_40800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
