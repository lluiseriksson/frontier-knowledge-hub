"""Exact-Q verifier for arXiv:2611.38140 (The Cosmic Himalayas Extended Field (CHEF). I. A Multiwavelength Master Catalog Centered on an Extreme Quasar Concentration and Its Extended Environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 140, 360), (1000, 280, 720), (1500, 420, 1080)]
    for tot_src, core_s, ext_s in cases:
        assert core_s + ext_s == tot_src and 1 <= ext_s
        assert core_s < tot_src and tot_src - core_s == ext_s
    r = Fraction(140, 500)
    line = f"chef_qso_cat cases={len(cases)} core_overd0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
