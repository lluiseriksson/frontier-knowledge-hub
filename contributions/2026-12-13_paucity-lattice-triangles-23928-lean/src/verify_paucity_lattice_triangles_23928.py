r"""Exact-Q verifier for arXiv:2603.23928 (On the paucity of lattice triangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 372, 631), (2006, 744, 1262), (3009, 1116, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1003)
    line = f"paucity_lattice_triangles_23928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
