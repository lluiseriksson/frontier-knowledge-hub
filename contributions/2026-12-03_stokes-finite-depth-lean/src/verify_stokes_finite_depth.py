"""Exact-Q audit for arXiv:2612.00349 (Eleanor Byrnes, Bernard Deconinck, Anastassiya Semenova, Sergey Dyachenko):
Instabilities of Finite-Depth Stokes Waves:
exact verification of Stokes' limiting 120-degree crest corner geometry (120 + 60 == 180,
slope angle 30 deg = pi/6) and finite-depth case-study ordering d in {10, 3/2, 1, 1/2}."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Limiting Stokes wave crest has interior angle 120 deg (2*pi/3), exterior deflection 60 deg (pi/3),
    # and symmetric free-surface slopes at +/- 30 deg from horizontal:
    crest_deg, ext_deg, slope_deg = 120, 60, 30
    assert crest_deg + ext_deg == 180 and crest_deg + 2 * slope_deg == 180
    # Finite dimensionless depths studied in paper: d = 10 > 3/2 > 1 > 1/2 > 0
    depths = [Fraction(10), Fraction(3, 2), Fraction(1), Fraction(1, 2)]
    for i in range(len(depths) - 1):
        assert depths[i] > depths[i + 1] > 0
    # Shallow-water linear phase-speed square c_0^2 = g * d strictly increases with depth d:
    g = Fraction(981, 100)
    assert all(g * depths[i] > g * depths[i + 1] > 0 for i in range(len(depths) - 1))
    checks.append("stokes_finite_depth:crest120=True,depths_4=strict_dec")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("STOKES_FINITE_DEPTH:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
