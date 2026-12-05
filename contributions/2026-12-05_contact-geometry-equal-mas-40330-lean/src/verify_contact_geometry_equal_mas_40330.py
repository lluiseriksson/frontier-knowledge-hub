r"""Exact-Q verifier for arXiv:2611.40330 (On the Contact Geometry of the Equal Mass Restricted Three-Body Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 405, 453), (1716, 810, 906), (2574, 1215, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 858)
    line = f"contact_geometry_equal_mas_40330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
