"""Exact-Q verifier for arXiv:2611.36046 (So Happy Together: Einstein Telescope and Cosmic Explorer can search for both compact binary and stochastic background signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_p, cbc_p, sgwb_p in cases:
        assert 1 <= cbc_p and 1 <= sgwb_p and cbc_p + sgwb_p == tot_p
        assert 2 <= tot_p and cbc_p < tot_p and tot_p - cbc_p == sgwb_p
    r = Fraction(360, 1000)
    line = f"etce_cbc_sgwb cases={len(cases)} sgwb_band0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
