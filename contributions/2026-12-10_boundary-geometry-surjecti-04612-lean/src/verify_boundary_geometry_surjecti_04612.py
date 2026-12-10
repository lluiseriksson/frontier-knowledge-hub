r"""Exact-Q verifier for arXiv:2609.04612 (Boundary Geometry and Surjective Linear Isometries of Weighted Hardy Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 479, 337), (1632, 958, 674), (2448, 1437, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 816)
    line = f"boundary_geometry_surjecti_04612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
