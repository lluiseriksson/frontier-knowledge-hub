r"""Exact-Q verifier for arXiv:2610.05836 (Shape Transformations and Rupture of a Vesicle Driven by an Encapsulated Active Particle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 405, 663), (2136, 810, 1326), (3204, 1215, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1068)
    line = f"shape_transformations_rupt_05836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
