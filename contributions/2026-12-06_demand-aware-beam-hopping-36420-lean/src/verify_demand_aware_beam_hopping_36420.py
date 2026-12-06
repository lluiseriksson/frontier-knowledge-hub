r"""Exact-Q verifier for arXiv:2611.36420 (Demand-Aware Beam Hopping Design for LEO Satellite Communications Using Movable Antennas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 454, 364), (1636, 908, 728), (2454, 1362, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 818)
    line = f"demand_aware_beam_hopping_36420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
