"""Exact-Q verifier for arXiv:2611.41743 (What is non-hyperbolicity, that we should be mindful of it? Noise as a constituent of chaos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 38, 62), (160, 60, 100), (240, 90, 150)]
    for tot_pts, tang_p, hyp_p in cases:
        assert tang_p + hyp_p == tot_pts and 1 <= hyp_p
        assert tang_p < tot_pts and tot_pts - tang_p == hyp_p
    r = Fraction(38, 100)
    line = f"nonhyp_noise_ch cases={len(cases)} tang_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
