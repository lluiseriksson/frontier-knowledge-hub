"""Exact-Q audit for arXiv:2612.03540 (Daniele Agostinelli, Mohammad Shojaeifard, Mattia Bacca):
Computational models for the adhesion of bio-inspired fibrillar arrays with defects:
exact verification of the contact-splitting principle: splitting total contact area A into N = m^2
equal circular fibrils of radius R/m preserves total area while multiplying total perimeter by m = sqrt(N)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Contact splitting: 1 contact of radius R vs N = m^2 fibrils of radius r = R / m (m = 2..10):
    R = Fraction(12)
    for m in range(2, 11):
        N = m * m
        r = R / m
        # Total area (in units of pi): N * r^2 == R^2 (exact area conservation!):
        assert N * r * r == R * R
        # Total perimeter (in units of 2*pi): N * r == m * R > R (strict adhesion gain factor m = sqrt(N)!):
        assert N * r == m * R and N * r > R
    checks.append("fibrillar_contact_split:m2_10=9/9,area_conserved=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FIBRILLAR_CONTACT_SPLIT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
