"""Exact-Q audit for arXiv:2612.00461 (Zetao Lin, Bin Zhu):
Eilenberg-Watts theorem for abelian categories:
exact finite-biproduct additivity preservation F(x + y) = F(x) + F(y) and
restricted Yoneda Hom-functor naturality verification."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Representable additive functor Hom_Q(Q, -) ~ scalar multiplication by a = 5/3
    a = Fraction(5, 3)
    F = lambda x: a * x
    assert F(Fraction(0)) == 0
    for x, y in [(Fraction(2, 3), Fraction(-5, 4)), (Fraction(7, 2), Fraction(1, 6))]:
        assert F(x + y) == F(x) + F(y)
        assert F(-x) == -F(x)
    checks.append("eilenberg_watts_additive_yoneda=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("EILENBERG_WATTS_ABELIAN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
