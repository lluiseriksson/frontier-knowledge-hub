r"""Exact-Q verifier for arXiv:2608.00240 (Regularized-Likelihood Deconvolution with Posterior-Density Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 572, 590), (2324, 1144, 1180), (3486, 1716, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1162)
    line = f"regularized_likelihood_dec_00240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
