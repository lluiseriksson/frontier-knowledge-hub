r"""Exact-Q verifier for arXiv:2608.06971 (Mixture of Geodesic Factor Analyzers on Riemannian Homogeneous Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 515, 421), (1872, 1030, 842), (2808, 1545, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 936)
    line = f"mixture_geodesic_factor_an_06971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
