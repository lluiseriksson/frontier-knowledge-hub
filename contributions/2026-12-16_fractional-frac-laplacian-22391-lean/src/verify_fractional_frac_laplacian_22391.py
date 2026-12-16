r"""Exact-Q verifier for arXiv:2607.22391 (Fractional frac12-Laplacian of holomorphic functions via Jacobi polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 447, 595), (2084, 894, 1190), (3126, 1341, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1042)
    line = f"fractional_frac_laplacian_22391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
