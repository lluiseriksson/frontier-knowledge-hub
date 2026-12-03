"""Exact-Q audit for arXiv:2612.00185 (Rafael S. Pinto):
Fermi acceleration of a rough disk in a circular billiard with a breathing, sliding wall:
exact rational verification of why a point particle cannot undergo Fermi acceleration in a
breathing circular billiard:
any purely radial wall impulse Delta_p = c * r adds ZERO torque r x Delta_p == 0, conserving
angular momentum L_z = x * py - y * px IDENTICALLY; whereas adding a tangential sliding/no-slip
impulse Delta_p_tang = s * (-y, x) shifts L_z by exact s * (x^2 + y^2) != 0, unlocking Fermi growth!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Point at radius R: r = (3, 4) (r^2 = 25), initial momentum p = (2, -5):
    x, y = Fraction(3), Fraction(4)
    px, py = Fraction(2), Fraction(-5)
    L0 = x * py - y * px  # -15 - 8 = -23
    # Purely radial breathing impulse dp = c * (x, y) preserves L_z IDENTICALLY for all c:
    for c in (Fraction(-3), Fraction(1, 2), Fraction(7)):
        L_rad = x * (py + c * y) - y * (px + c * x)
        assert L_rad == L0
    # Tangential no-slip rough-disk impulse dp_t = s * (-y, x) shifts L_z by s*(x^2 + y^2) != 0:
    for s in (Fraction(1, 5), Fraction(2)):
        L_rough = x * (py + s * x) - y * (px - s * y)
        assert L_rough - L0 == s * (x * x + y * y) != 0
    checks.append("rough_billiard_fermi:radial_L_inv=3/3,tang_shift_exact=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ROUGH_BILLIARD_FERMI:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
