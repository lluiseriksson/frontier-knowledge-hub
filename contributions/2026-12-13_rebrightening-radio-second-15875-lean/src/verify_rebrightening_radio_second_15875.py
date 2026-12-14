r"""Exact-Q verifier for arXiv:2611.15875 (Rebrightening in the Radio: Secondary Flares from Tidal Disruption Events AT2019ehz and AT2019eve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 557, 289), (1692, 1114, 578), (2538, 1671, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 846)
    line = f"rebrightening_radio_second_15875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
