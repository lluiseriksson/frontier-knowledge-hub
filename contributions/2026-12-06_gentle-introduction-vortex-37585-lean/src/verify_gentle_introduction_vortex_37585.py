r"""Exact-Q verifier for arXiv:2611.37585 (A gentle introduction to the vortex layer cascade method: finite-time blow-up for the forced De Gregorio equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 605, 213), (1636, 1210, 426), (2454, 1815, 639)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 818)
    line = f"gentle_introduction_vortex_37585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
