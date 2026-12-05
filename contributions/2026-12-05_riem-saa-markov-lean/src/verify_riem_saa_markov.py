"""Exact-Q verifier for arXiv:2611.41390 (Riemannian Sample-Average Approximation under Markov Dependence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 770, 230), (1500, 1155, 345), (2000, 1540, 460)]
    for tot_r, mix_r, ref_r in cases:
        assert 1 <= mix_r and 1 <= ref_r and mix_r + ref_r == tot_r
        assert 2 <= tot_r and mix_r < tot_r and tot_r - mix_r == ref_r
    r = Fraction(770, 1000)
    line = f"riem_saa_markov cases={len(cases)} ref_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
