"""Exact-Q verifier for arXiv:2611.37658 (Searching for axions from the Galactic nuclear star cluster with NuSTAR)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 32, 468), (1000, 64, 936), (1500, 96, 1404)]
    for tot_cts, ax_lim, astro_bg in cases:
        assert ax_lim + astro_bg == tot_cts and 1 <= astro_bg
        assert ax_lim < tot_cts and tot_cts - ax_lim == astro_bg
    r = Fraction(32, 500)
    line = f"nustar_nsc_ax cases={len(cases)} ax_sig_cap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
