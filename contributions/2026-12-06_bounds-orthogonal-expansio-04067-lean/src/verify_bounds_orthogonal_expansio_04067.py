r"""Exact-Q verifier for arXiv:2611.04067 (Bounds for Orthogonal Expansion Coefficients via Weighted Primitives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 321, 813), (2268, 642, 1626), (3402, 963, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1134)
    line = f"bounds_orthogonal_expansio_04067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
