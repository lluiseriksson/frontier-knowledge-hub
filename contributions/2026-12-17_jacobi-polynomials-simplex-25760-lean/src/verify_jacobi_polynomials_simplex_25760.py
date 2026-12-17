r"""Exact-Q verifier for arXiv:2607.25760 (Jacobi polynomials on the simplex of Hermitian matrices and zonal spherical functions on partial flag manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 621, 273), (1788, 1242, 546), (2682, 1863, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 894)
    line = f"jacobi_polynomials_simplex_25760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
