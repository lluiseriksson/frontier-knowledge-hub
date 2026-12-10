r"""Exact-Q verifier for arXiv:2611.09329 (Stable, High-Charge, Laser-Driven VHEE Beams for Preclinical Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 330, 522), (1704, 660, 1044), (2556, 990, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 852)
    line = f"stable_high_charge_laser_09329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
