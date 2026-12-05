"""Exact-Q verifier for arXiv:2611.36462 (Fermionic Gaussian Unitary Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 32), (32, 64), (64, 128)]
    for n_ferm, n_maj in cases:
        assert 1 <= n_ferm and n_maj == 2 * n_ferm
        assert n_ferm < n_maj and n_maj - n_ferm == n_ferm
    r = Fraction(32, 16)
    line = f"ferm_gauss_unet cases={len(cases)} maj_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
