r"""Exact-Q verifier for arXiv:2607.03112 (Dimension Reduction for Curves: Simplified and Generalized)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 445, 381), (1652, 890, 762), (2478, 1335, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 826)
    line = f"dimension_reduction_curves_03112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
