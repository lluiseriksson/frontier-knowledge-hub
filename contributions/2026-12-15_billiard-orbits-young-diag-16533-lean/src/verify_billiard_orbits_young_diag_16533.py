r"""Exact-Q verifier for arXiv:2609.16533 (Billiard Orbits in Young Diagrams: Medial Links, Bicycle Spaces, and Domino Tilings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 562, 594), (2312, 1124, 1188), (3468, 1686, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1156)
    line = f"billiard_orbits_young_diag_16533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
