"""Exact-Q audit for arXiv:2612.03924 (Li Chen, Qiang Tu):
Lp Brunn-Minkowski theory for Fuchsian convex bodies in Minkowski space:
reversed Lorentzian Cauchy-Schwarz identity and reversed Minkowski superadditivity."""
from fractions import Fraction
import hashlib

def lorentz_sq(t, x): return t * t - x * x
def lorentz_dot(t1, x1, t2, x2): return t1 * t2 - x1 * x2

def main():
    checks = []
    # Timelike future-directed vectors u = (5, 3) (|u|_L = 4), v = (13, 5) (|v|_L = 12)
    t1, x1 = Fraction(5), Fraction(3)
    t2, x2 = Fraction(13), Fraction(5)
    nu2 = lorentz_sq(t1, x1)  # 16 = 4^2
    nv2 = lorentz_sq(t2, x2)  # 144 = 12^2
    dot = lorentz_dot(t1, x1, t2, x2)  # 65 - 15 = 50
    # Reversed Cauchy-Schwarz: dot^2 - nu2*nv2 = (t1*x2 - t2*x1)^2 = (25 - 39)^2 = 196 > 0
    assert dot**2 - nu2 * nv2 == (t1 * x2 - t2 * x1)**2 == 196 > 0
    # Reversed Minkowski inequality: |u + v|_L^2 = 18^2 - 8^2 = 260 > (4 + 12)^2 = 256!
    nsum2 = lorentz_sq(t1 + t2, x1 + x2)
    assert nsum2 == 260 > 256 == (4 + 12)**2
    checks.append(f"rev_CS_gap={dot**2 - nu2*nv2},rev_Mink:{nsum2}>{(4+12)**2}")

    # Collinear equality case: u = (5, 3), v = (10, 6) -> dot^2 = nu2*nv2, |u+v|_L = |u|_L + |v|_L
    assert lorentz_dot(5, 3, 10, 6)**2 == lorentz_sq(5, 3) * lorentz_sq(10, 6)
    assert lorentz_sq(15, 9) == (4 + 8)**2 == 144
    checks.append("collinear_equality=144")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FUCHSIAN_REVERSED_BM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
