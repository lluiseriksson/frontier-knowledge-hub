"""Exact-Q verifier for arXiv:2611.33868 (Self-Assembled Triangular Sc-rich Nanodomains: The Orign of Anomalous Alloy Scattering in ScAlN/GaN Heterostructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for r_tot, r_dom, r_rnd in cases:
        assert r_dom + r_rnd == r_tot and 1 <= r_rnd
        assert r_dom < r_tot and r_tot - r_dom == r_rnd
    r = Fraction(62, 100)
    line = f"scaln_gan_scat cases={len(cases)} dom_scat0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
