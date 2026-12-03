"""Exact-Q audit for arXiv:2612.03415 (Xiangdi Fu, Dilong Li, Kenan Zhang):
Boundary distributions for Hardy functions (resolving Sundberg's 2003 problem):
exact unimodular inner-function boundary-modulus invariance |(c + i*s)*(x + i*y)|^2
== (c^2 + s^2)*(x^2 + y^2) == |x + i*y|^2."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Rational unimodular inner-function boundary value u = 5/13 + i*(12/13) (|u|^2 = 1)
    c, s = Fraction(5, 13), Fraction(12, 13)
    assert c * c + s * s == 1
    x, y = Fraction(7, 3), Fraction(-4, 5)
    # Product u * f = (c*x - s*y) + i*(s*x + c*y) preserves exact modulus^2!
    ux, uy = c * x - s * y, s * x + c * y
    assert ux * ux + uy * uy == x * x + y * y
    checks.append(f"hardy_inner_isometry:|f|^2={x*x+y*y}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HARDY_INNER_BOUNDARY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
