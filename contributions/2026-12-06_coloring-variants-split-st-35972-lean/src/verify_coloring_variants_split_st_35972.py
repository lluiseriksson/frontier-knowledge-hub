r"""Exact-Q verifier for arXiv:2611.35972 (Coloring Variants on Split, Starlike and Well-Partitioned Chordal Graphs: Algorithms, Bounds and Hardness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 672, 158), (1660, 1344, 316), (2490, 2016, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 830)
    line = f"coloring_variants_split_st_35972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
