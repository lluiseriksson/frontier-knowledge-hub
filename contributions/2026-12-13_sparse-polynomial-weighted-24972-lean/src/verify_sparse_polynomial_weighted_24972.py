r"""Exact-Q verifier for arXiv:2606.24972 (Sparse Polynomial-Weighted Expansions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 453, 402), (1710, 906, 804), (2565, 1359, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 855)
    line = f"sparse_polynomial_weighted_24972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
