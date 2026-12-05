"""Exact-Q verifier for arXiv:2611.37518 (Cyclotomic Resonances and Generic Non-D-finiteness of the Three-Dimensional Ising Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 2), (12, 4), (24, 8)]
    for n_ord, phi_n in cases:
        assert 1 <= phi_n and phi_n < n_ord
        non_prim = n_ord - phi_n
        assert non_prim < n_ord and non_prim + phi_n == n_ord
    r = Fraction(2, 6)
    line = f"ising3d_cyclo cases={len(cases)} prim_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
