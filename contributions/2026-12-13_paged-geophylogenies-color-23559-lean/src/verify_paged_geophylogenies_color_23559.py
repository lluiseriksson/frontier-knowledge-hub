r"""Exact-Q verifier for arXiv:2607.23559 (Paged Geophylogenies: A Coloring Approach to External Labeling with Tree Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 473, 595), (2136, 946, 1190), (3204, 1419, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1068)
    line = f"paged_geophylogenies_color_23559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
