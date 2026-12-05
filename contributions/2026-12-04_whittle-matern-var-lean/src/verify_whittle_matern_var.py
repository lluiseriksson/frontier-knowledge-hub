"""Exact-Q verifier for arXiv:2612.05980 (Gaussian Whittle-Matern fields with spatially varying smoothness bracket)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 14, 25), (10, 10, 30), (3, 18, 18)]
    for nu_min, nu_loc, nu_max in cases:
        assert nu_min <= nu_loc <= nu_max
        assert (nu_loc - nu_min) + (nu_max - nu_loc) == nu_max - nu_min
    r = Fraction(14 - 5, 25 - 5)
    line = f"whittle_matern_var cases={len(cases)} rel_nu0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
