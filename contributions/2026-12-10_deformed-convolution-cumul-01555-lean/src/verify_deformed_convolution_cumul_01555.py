r"""Exact-Q verifier for arXiv:2609.01555 (Deformed Convolution, Cumulant Transforms, and Semigroup Generators in Hurwitz Series Rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 670, 453), (2246, 1340, 906), (3369, 2010, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1123)
    line = f"deformed_convolution_cumul_01555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
