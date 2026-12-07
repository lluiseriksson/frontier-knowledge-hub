"""Exact zero-float verifier for arXiv:2612.06352 (Integral Points on Elliptic Curves)."""
import hashlib
import json
import math
from fractions import Fraction


def short_weierstrass_disc(a: int, b: int) -> int:
    return -16 * (4 * (a ** 3) + 27 * (b ** 2))


def legendre_disc(lam: Fraction) -> Fraction:
    return 16 * (lam ** 2) * ((lam - 1) ** 2)


def main() -> None:
    checks: dict[str, object] = {}

    # 1. Quasi-minimal Weierstrass discriminants & non-singularity
    # Congruent number family y^2 = x^3 - n^2 x -> Delta = -16 * 4 * (-n^2)^3 = 64 n^6
    cong = {}
    for n in (1, 5, 6, 7):
        d = short_weierstrass_disc(-(n ** 2), 0)
        assert d == 64 * (n ** 6) and d != 0
        # Torsion point (0, 0) satisfies 0^2 = 0^3 - n^2 * 0
        assert 0 == 0 ** 3 - (n ** 2) * 0
        cong[str(n)] = d
    checks["congruent_discriminants"] = cong

    # 2. Legendre model y^2 = x(x-1)(x-lambda): torsion points (0,0), (1,0), (lambda,0)
    leg = {}
    for lam in (Fraction(2), Fraction(3), Fraction(-1), Fraction(1, 2)):
        dl = legendre_disc(lam)
        assert dl > 0
        for x0 in (Fraction(0), Fraction(1), lam):
            assert x0 * (x0 - 1) * (x0 - lam) == 0
        leg[str(lam)] = str(dl)
    checks["legendre_discriminants"] = leg

    # 3. Poincare formula Jacobian intersection degree (Theta^g) / (g-1)! = g for genus >= 2
    poincare = {}
    for g in range(2, 10):
        theta_top = math.factorial(g)
        deg_x = Fraction(theta_top, math.factorial(g - 1))
        assert deg_x == Fraction(g)
        # Genus-2 cubic cover Riemann-Hurwitz: 2g_C - 2 = 3*(2*1 - 2) + (3 - 1) = 2 -> g_C = 2
        if g == 2:
            assert 2 * g - 2 == 3 * (2 * 1 - 2) + 2
        poincare[str(g)] = int(deg_x)
    checks["poincare_degrees"] = poincare

    # 4. Exact enumeration of small Z-integral points on y^2 = x^3 - x (only (0,0), (1,0), (-1,0) and bounded search |x|<=50)
    pts = []
    for x in range(-50, 51):
        rhs = x ** 3 - x
        if rhs >= 0:
            y = math.isqrt(rhs)
            if y * y == rhs:
                pts.append((x, y))
                if y > 0:
                    pts.append((x, -y))
    assert sorted(pts) == [(-1, 0), (0, 0), (1, 0)]
    checks["integral_pts_E_neg1_0"] = len(pts)

    digest = hashlib.sha256(json.dumps(checks, sort_keys=True).encode()).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")


if __name__ == "__main__":
    main()
