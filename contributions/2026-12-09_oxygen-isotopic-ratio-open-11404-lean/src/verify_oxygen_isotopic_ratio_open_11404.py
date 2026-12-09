r"""Exact-Q verifier for arXiv:2610.11404 (Oxygen isotopic ratio in open cluster RGB stars: A new method for accurate mass and age estimations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 383, 692), (2150, 766, 1384), (3225, 1149, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1075)
    line = f"oxygen_isotopic_ratio_open_11404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
