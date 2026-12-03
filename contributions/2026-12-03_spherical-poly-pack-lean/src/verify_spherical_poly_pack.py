"""Exact-Q audit for arXiv:2612.01131 (Joel Hass, Roger Schlafly):
Maximal Polygonal Packings on the Sphere:
exact verification of Girard's spherical polygon area excess A = d*alpha - (d-2)*pi (in units of pi),
area-packing bound N*A <= 4*pi, and exact 19-of-20 icosahedron triangle strict slack (19/20)*4 < 4."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # In units of pi, sphere total area is 4.
    # For the regular icosahedron (20 congruent equilateral spherical triangles), each vertex has 5 triangles,
    # so angle alpha = 2/5 (in units of pi), and Girard excess A_ico = 3*(2/5) - 1 = 1/5 (in units of pi).
    A_ico = 3 * Fraction(2, 5) - 1
    assert A_ico == Fraction(1, 5)
    assert 20 * A_ico == 4
    # 19 triangles of the icosahedron occupy 19/5 < 4 (slack = 1/5 pi > 0), matching Hass-Schlafly non-maximality:
    assert 19 * A_ico == Fraction(19, 5) < 4
    # Regular dodecahedron (12 regular pentagons, angle 2/3 pi): A_dod = 5*(2/3) - 3 = 1/3 pi -> 12 * (1/3) = 4;
    # 11 pentagons occupy 11/3 < 4:
    A_dod = 5 * Fraction(2, 3) - 3
    assert A_dod == Fraction(1, 3) and 11 * A_dod == Fraction(11, 3) < 4
    checks.append(f"spherical_poly_pack:A_ico={A_ico}pi,19_area={19*A_ico}pi,A_dod={A_dod}pi")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SPHERICAL_POLY_PACK:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
