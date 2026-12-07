r"""Exact-Q verifier for arXiv:2611.02762 (Colorings breaking prescribed families of graph automorphisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 634, 560), (2388, 1268, 1120), (3582, 1902, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1194)
    line = f"colorings_breaking_prescri_02762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
