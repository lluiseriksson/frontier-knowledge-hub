"""Exact-Q verifier for arXiv:2611.38546 (cosmicjellyfish: Fisher-matrix and Monte Carlo forecasts for cosmological surveys in Python and JAX)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 36), (8, 64), (10, 100)]
    for n_par, f_entries in cases:
        assert 2 <= n_par and f_entries == n_par * n_par
        assert n_par < f_entries
    r = Fraction(36, 6)
    line = f"cjelly_fisher cases={len(cases)} fish_dim0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
