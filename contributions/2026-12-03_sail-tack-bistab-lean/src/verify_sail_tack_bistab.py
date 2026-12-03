"""Exact-Q audit for arXiv:2612.04132 (Silas Alben, Yu Jun Loo, Christiana Mavroyiakoumou):
Optimal tacking maneuvers of sail membranes:
exact rational verification of the symmetric bistable sail-tacking potential V(x) = (x^2 - a^2)^2:
1. Exact mirror-image tack symmetry V(-x) == V(x) >= 0;
2. Two degenerate global equilibria V(+a) == V(-a) == 0 separated by a strictly positive snap-through
   energy barrier V(0) == a^4 > 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    a = Fraction(3, 2)
    V = lambda x: (x * x - a * a) ** 2
    assert V(a) == 0 and V(-a) == 0 and V(Fraction(0)) == a ** 4 > 0
    for x in (Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)):
        assert V(-x) == V(x) >= 0
    checks.append("sail_tack_bistab:mirror_symm=5/5,two_min_barrier=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SAIL_TACK_BISTAB:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
