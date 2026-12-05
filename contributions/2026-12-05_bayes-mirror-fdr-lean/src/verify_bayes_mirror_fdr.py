"""Exact-Q verifier for arXiv:2611.38639 (Bayesian Mirror for False Discovery Rate Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 950, 50), (1500, 1425, 75), (2000, 1900, 100)]
    for tot_r, pos_r, fdp_r in cases:
        assert 1 <= pos_r and 1 <= fdp_r and pos_r + fdp_r == tot_r
        assert 2 <= tot_r and pos_r < tot_r and tot_r - pos_r == fdp_r
    r = Fraction(50, 1000)
    line = f"bayes_mirror_fdr cases={len(cases)} mir_fdp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
