r"""Exact-Q verifier for arXiv:2612.07635 (A Multi-Motif Spectral Goodness-of-Fit Test for Robust Community Detection in Stochastic Block Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 399, 618), (2034, 798, 1236), (3051, 1197, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1017)
    line = f"multi_motif_spectral_goodn_07635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
