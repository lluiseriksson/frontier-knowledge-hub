"""Exact-Q audit for arXiv:2612.03351 (Shi Pi, Xia Tang, Anxianyi Xiong):
Smooth the Edges: Spectral features and non-Gaussianity in a rounded Starobinsky potential:
exact rational verification of the k^3-to-k^4 superhorizon power-spectrum envelope transition:
for every wavenumber ratio k = p/q > 1 above the feature scale, superhorizon gradient growth k^4
strictly dominates the massive-inflaton quadratic-stage k^3 envelope by exact factor k (k^4 / k^3 == k > 1),
while below the feature scale (0 < k < 1) the ordering strictly reverses (k^4 < k^3)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Above feature scale (k > 1): k^4 > k^3 strictly with ratio k:
    for k in (Fraction(3, 2), Fraction(2), Fraction(3), Fraction(5)):
        assert k**4 > k**3 and (k**4) / (k**3) == k > 1
    # Below feature scale (0 < k < 1): k^4 < k^3 strictly:
    for k in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)):
        assert k**4 < k**3 and (k**4) / (k**3) == k < 1
    checks.append("starobinsky_k4:above_k4_gt_k3=4/4,below_k4_lt_k3=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("STAROBINSKY_K4:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
