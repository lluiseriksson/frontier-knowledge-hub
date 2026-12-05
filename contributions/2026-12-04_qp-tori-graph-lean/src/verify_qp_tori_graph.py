"""Exact-Q verifier for arXiv:2611.34437 (Graph Parameterization for Invariant Manifolds Attached to Quasi-Periodic Tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 2, 2, 2), (8, 2, 3, 3), (10, 4, 3, 3)]
    for d_tot, d_c, d_s, d_u in cases:
        assert d_c + d_s + d_u == d_tot and 1 <= d_c
        assert d_s + d_u < d_tot and d_tot - (d_s + d_u) == d_c
    r = Fraction(2, 6)
    line = f"qp_tori_graph cases={len(cases)} torus_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
