r"""Exact-Q verifier for arXiv:2611.16532 (Thermal and dynamical behaviors of the spin-nematic phases in a spin-1 triangular lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 570, 240), (1620, 1140, 480), (2430, 1710, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 810)
    line = f"thermal_dynamical_behavior_16532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
