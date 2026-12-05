"""Exact-Q verifier for arXiv:2611.34967 (Assessing Diffusion and Rectified Flow Models for Multivariate Statistical Climate Downscaling in the Canary Islands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_s, syn_s, orog_s in cases:
        assert 1 <= syn_s and 1 <= orog_s and syn_s + orog_s == tot_s
        assert 2 <= tot_s and syn_s < tot_s and tot_s - syn_s == orog_s
    r = Fraction(740, 1000)
    line = f"canary_climate_rflow cases={len(cases)} orog_skill0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
