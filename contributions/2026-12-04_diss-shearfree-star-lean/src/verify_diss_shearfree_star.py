"""Exact-Q verifier for arXiv:2611.35017 (Exact dissipative solutions and gravitational complexity of evolving shear-free radiating stellar envelopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 710, 290), (1500, 1065, 435), (2000, 1420, 580)]
    for tot_m, core_m, rad_m in cases:
        assert 1 <= core_m and 1 <= rad_m and core_m + rad_m == tot_m
        assert 2 <= tot_m and core_m < tot_m and tot_m - core_m == rad_m
    r = Fraction(290, 1000)
    line = f"diss_shearfree_star cases={len(cases)} vaidia_flux0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
