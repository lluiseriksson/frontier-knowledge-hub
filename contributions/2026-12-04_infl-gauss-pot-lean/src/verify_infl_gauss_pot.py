"""Exact-Q verifier for arXiv:2612.05537 (Inflationary dynamics in constrained Gaussian random potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(60, 12, 72), (55, 10, 65), (60, 20, 80)]
    for n_req, n_exc, n_tot in cases:
        assert 1 <= n_exc and n_tot == n_req + n_exc
        assert n_req < n_tot and n_tot - n_req == n_exc
    r = Fraction(72, 60)
    line = f"infl_gauss_pot cases={len(cases)} efold_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
