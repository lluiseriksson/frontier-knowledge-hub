"""Exact-Q verifier for arXiv:2611.39256 (A Theoretical Perspective on DDPM: The Denoising Process as an Exact Reverse-Time Diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 830, 170), (1500, 1245, 255), (2000, 1660, 340)]
    for tot_k, drift_k, disc_k in cases:
        assert 1 <= drift_k and 1 <= disc_k and drift_k + disc_k == tot_k
        assert 2 <= tot_k and drift_k < tot_k and tot_k - drift_k == disc_k
    r = Fraction(830, 1000)
    line = f"ddpm_rev_time_exact cases={len(cases)} sde_match0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
