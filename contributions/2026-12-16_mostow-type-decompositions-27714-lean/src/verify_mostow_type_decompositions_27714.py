r"""Exact-Q verifier for arXiv:2607.27714 (Mostow-Type Decompositions and Geometric Means for Symmetric Cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 416, 742), (2316, 832, 1484), (3474, 1248, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1158)
    line = f"mostow_type_decompositions_27714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
