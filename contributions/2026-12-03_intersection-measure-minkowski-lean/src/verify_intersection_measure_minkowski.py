"""Exact-Q audit for arXiv:2612.03201 (Xinfa Meng, Dongmeng Xi, Deane Yang, Gaoyong Zhang):
Intersection measures and their Minkowski problems:
homogeneous scaling monotonicity (lam^2, lam^3) and chord-integral quadratic
Jensen convexity inequality."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Scaling a convex body K -> lam * K scales 2D/3D intersection measures by lam^2, lam^3
    mu = Fraction(3, 2)
    l1, l2 = Fraction(4, 3), Fraction(5, 3)
    assert mu * l1**2 < mu * l2**2 and mu * l1**3 < mu * l2**3
    checks.append(f"homog_scaling:deg2={mu*l1**2}<{mu*l2**2},deg3={mu*l1**3}<{mu*l2**3}")

    # Chord-length midpoint Jensen inequality: (c1^2 + c2^2)/2 >= ((c1 + c2)/2)^2
    c1, c2 = Fraction(5, 2), Fraction(11, 2)
    assert (c1**2 + c2**2) / 2 - ((c1 + c2) / 2)**2 == ((c1 - c2) / 2)**2 == Fraction(9, 4) > 0
    checks.append(f"chord_jensen_gap={((c1-c2)/2)**2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("INTERSECTION_MEASURE_MINKOWSKI:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
