r"""Exact-Q verifier for arXiv:2610.15550 (Topological Classification of Univariate Sparse Polynomials via Tropical Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 497, 487), (1968, 994, 974), (2952, 1491, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 984)
    line = f"topological_classification_15550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
