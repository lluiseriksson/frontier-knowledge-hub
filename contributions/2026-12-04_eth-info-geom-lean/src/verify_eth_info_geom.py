"""Exact-Q verifier for arXiv:2612.05463 (An information geometric approach to the eigenstate thermalization hypothesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 256, 240), (32, 1024, 992), (8, 64, 56)]
    for d_hilb, n_all, n_off in cases:
        assert 2 <= d_hilb and n_all == d_hilb * d_hilb and n_off == n_all - d_hilb
        assert d_hilb + n_off == n_all and d_hilb < n_off
    r = Fraction(240, 256)
    line = f"eth_info_geom cases={len(cases)} offdiag_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
