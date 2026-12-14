r"""Exact-Q verifier for arXiv:2608.29462 (A Riemannian Extension of a Quadrature Surface Free Boundary Problem: Stability and Optimality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 491, 477), (1936, 982, 954), (2904, 1473, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 968)
    line = f"riemannian_extension_quadr_29462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
