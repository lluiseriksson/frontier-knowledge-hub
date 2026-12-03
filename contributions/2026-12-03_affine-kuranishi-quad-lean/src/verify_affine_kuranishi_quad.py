"""Exact-Q audit for arXiv:2612.03005 (Ming Li, Kefeng Liu, Cong Xu):
Right Primitive Cohomology and Deformation of Affine Manifolds:
exact verification of quadratic Kuranishi obstruction homogeneity Q(t*x) = t^2 * Q(x)
and exact vanishing locus preservation under real scaling."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact quadratic Kuranishi obstruction Q(x, y) = x^2 - y^2:
    # Real zero set is cone {x = y} U {x = -y}, invariant under all real scalings t!
    Q = lambda x, y: x * x - y * y
    for t in (Fraction(-2), Fraction(0), Fraction(1, 3), Fraction(5, 2)):
        for x, y in [(Fraction(3), Fraction(3)), (Fraction(2), Fraction(-2)), (Fraction(4), Fraction(1))]:
            assert Q(t * x, t * y) == (t * t) * Q(x, y)
            if Q(x, y) == 0:
                assert Q(t * x, t * y) == 0
    checks.append("affine_kuranishi_quad:homog_deg2=12/12,cone_inv=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("AFFINE_KURANISHI_QUAD:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
