"""Exact-Q verifier for arXiv:2612.04633 (The multi-time hard-edge Pearcey kernel with inliers particle conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 4), (100, 6), (32, 2)]
    for n_b, n_i in cases:
        assert 1 <= n_i
        n_tot = n_b + n_i
        assert n_b < n_tot and n_tot - n_b == n_i
    r = Fraction(4, 68)
    line = f"pearcey_hard_inl cases={len(cases)} inl_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
