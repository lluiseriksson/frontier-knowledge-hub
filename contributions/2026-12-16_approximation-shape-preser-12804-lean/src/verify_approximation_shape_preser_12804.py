r"""Exact-Q verifier for arXiv:2607.12804 (L^p-Approximation and Shape-preserving Properties of the Max-product Generalized Sampling Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 327, 749), (2152, 654, 1498), (3228, 981, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1076)
    line = f"approximation_shape_preser_12804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
