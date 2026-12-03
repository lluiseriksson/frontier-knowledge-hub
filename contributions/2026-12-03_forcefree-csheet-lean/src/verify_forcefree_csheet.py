"""Exact-Q audit for arXiv:2612.00390 (Ivan Y. Vasko, Katelyn Youngjohn, Zubair I. Shaikh, Vladimir V. Kocharovsky):
Kinetic Models of Nearly Force-Free Current Sheets:
exact rational verification of constant-modulus magnetic-field rotation across a planar force-free
current sheet (B_z == 0, B_x(z) = B0 * c(z), B_y(z) = B0 * s(z) with c^2 + s^2 == 1):
1. Magnetic pressure B^2 / (2*mu0) == B0^2 / (2*mu0) is STRICTLY CONSTANT across the entire sheet;
2. Current density J ~ (-dB_y/dz, dB_x/dz) is STRICTLY PARALLEL to B (Lorentz force J x B == 0!)
   when (c, s) = ((1-u^2)/(1+u^2), 2u/(1+u^2)) rotates uniformly along the rational unit circle!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    B0 = Fraction(5)
    # Sample 5 cross-sheet positions u in {-2, -1, 0, 1, 2} along rational force-free rotation:
    for u in (Fraction(-2), Fraction(-1), Fraction(0), Fraction(1), Fraction(2)):
        bx = B0 * (1 - u * u) / (1 + u * u)
        by = B0 * (2 * u) / (1 + u * u)
        assert bx * bx + by * by == B0 * B0
        # Exact derivative (dbx/du, dby/du) = B0 * (-4u/(1+u^2)^2, 2*(1-u^2)/(1+u^2)^2):
        # J = (-dby/du, dbx/du) -> check exact force-free Lorentz cross product J_x*B_y - J_y*B_x == 0!!
        dbx = B0 * (-4 * u) / ((1 + u * u) ** 2)
        dby = B0 * (2 * (1 - u * u)) / ((1 + u * u) ** 2)
        jx, jy = -dby, dbx
        assert jx * by - jy * bx == 0  # ZERO LORENTZ FORCE J x B == 0!
    checks.append("forcefree_csheet:const_B2=5/5,lorentz_JxB_zero=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FORCEFREE_CSHEET:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
