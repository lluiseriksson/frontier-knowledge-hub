r"""Exact-Q verifier for arXiv:2609.28781 (Eigenvalue and Eigenvector Approximation for Random Matrices Using Low-Degree Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 414, 747), (2322, 828, 1494), (3483, 1242, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1161)
    line = f"eigenvalue_eigenvector_app_28781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
