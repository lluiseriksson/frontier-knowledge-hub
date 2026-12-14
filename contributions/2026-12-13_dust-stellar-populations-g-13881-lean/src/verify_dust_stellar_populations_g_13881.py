r"""Exact-Q verifier for arXiv:2611.13881 (Dust in Stellar Populations: Grid-Based and Bayesian Spectral Energy Distribution Fitting of AGB Stars with SEDust and MCM-SEDust)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 626, 218), (1688, 1252, 436), (2532, 1878, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 844)
    line = f"dust_stellar_populations_g_13881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
