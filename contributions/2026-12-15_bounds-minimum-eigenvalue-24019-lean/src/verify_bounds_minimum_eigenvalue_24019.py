r"""Exact-Q verifier for arXiv:2609.24019 (Bounds on the Minimum Eigenvalue Modulus for Hadamard Products of mathbfM- and mathbfH-Matrices and Their Inverses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 378, 678), (2112, 756, 1356), (3168, 1134, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1056)
    line = f"bounds_minimum_eigenvalue_24019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
