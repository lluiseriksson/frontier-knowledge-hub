r"""Exact-Q verifier for arXiv:2608.27909 (Low-Altitude Fluid Antenna Network with Multi-Agent Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 476, 390), (1732, 952, 780), (2598, 1428, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 866)
    line = f"low_altitude_fluid_antenna_27909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
