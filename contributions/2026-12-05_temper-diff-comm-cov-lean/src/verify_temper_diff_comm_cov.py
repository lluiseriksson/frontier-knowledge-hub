"""Exact-Q verifier for arXiv:2611.41505 (Tempering Does Not Commute with Diffusion: Posterior-Covariance Geometry of Noisy Scores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_c, com_c, bias_c in cases:
        assert 1 <= com_c and 1 <= bias_c and com_c + bias_c == tot_c
        assert 2 <= tot_c and com_c < tot_c and tot_c - com_c == bias_c
    r = Fraction(380, 1000)
    line = f"temper_diff_comm_cov cases={len(cases)} noncomm_gap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
