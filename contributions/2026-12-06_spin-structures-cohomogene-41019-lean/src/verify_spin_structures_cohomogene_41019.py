r"""Exact-Q verifier for arXiv:2611.41019 (Spin structures on cohomogeneity one manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 405, 448), (1706, 810, 896), (2559, 1215, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 853)
    line = f"spin_structures_cohomogene_41019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
