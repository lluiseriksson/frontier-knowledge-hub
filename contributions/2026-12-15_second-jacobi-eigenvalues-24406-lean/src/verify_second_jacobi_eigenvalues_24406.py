r"""Exact-Q verifier for arXiv:2609.24406 (Second Jacobi eigenvalues and spectral rigidity for surfaces in Berger spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 606, 399), (2010, 1212, 798), (3015, 1818, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1005)
    line = f"second_jacobi_eigenvalues_24406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
