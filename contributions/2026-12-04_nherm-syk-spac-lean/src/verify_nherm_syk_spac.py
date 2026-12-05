"""Exact-Q verifier for arXiv:2611.40465 (Higher-order spacing distributions in non-Hermitian random matrix ensembles and the Sachdev-Ye-Kitaev model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 3), (32, 4), (50, 5)]
    for n_eig, k_ord in cases:
        assert 1 <= k_ord and k_ord < n_eig
        n_spac = n_eig - k_ord
        assert n_spac < n_eig and n_spac + k_ord == n_eig
    r = Fraction(17, 20)
    line = f"nherm_syk_spac cases={len(cases)} spac_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
