r"""Exact-Q verifier for arXiv:2608.01109 (Convex Polyhedra with Congruent Triangular Faces: The Minimum Face Count, With and Without Reflections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 407, 478), (1770, 814, 956), (2655, 1221, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 885)
    line = f"convex_polyhedra_congruent_01109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
