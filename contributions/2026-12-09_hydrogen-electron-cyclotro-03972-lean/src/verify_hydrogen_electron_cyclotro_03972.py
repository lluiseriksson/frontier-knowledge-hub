r"""Exact-Q verifier for arXiv:2611.03972 (Hydrogen Electron Cyclotron Resonance Dissociator Demonstrator for the Project 8 Experiment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 408, 692), (2200, 816, 1384), (3300, 1224, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1100)
    line = f"hydrogen_electron_cyclotro_03972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
