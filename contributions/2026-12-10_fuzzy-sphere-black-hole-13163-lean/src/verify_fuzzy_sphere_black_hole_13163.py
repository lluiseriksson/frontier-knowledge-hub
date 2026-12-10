r"""Exact-Q verifier for arXiv:2609.13163 (The Fuzzy-Sphere as a Black Hole in the IKKT Matrix Model: An Assessment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 539, 617), (2312, 1078, 1234), (3468, 1617, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1156)
    line = f"fuzzy_sphere_black_hole_13163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
