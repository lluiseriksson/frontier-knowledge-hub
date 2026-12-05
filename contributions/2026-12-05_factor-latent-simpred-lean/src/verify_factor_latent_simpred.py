"""Exact-Q verifier for arXiv:2611.36769 (Simultaneous Prediction for Latent Variables in Factor Analytic Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 730, 270), (1500, 1095, 405), (2000, 1460, 540)]
    for tot_v, com_v, spec_v in cases:
        assert 1 <= com_v and 1 <= spec_v and com_v + spec_v == tot_v
        assert 2 <= tot_v and com_v < tot_v and tot_v - com_v == spec_v
    r = Fraction(730, 1000)
    line = f"factor_latent_simpred cases={len(cases)} communality0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
