"""Exact-Q audit for arXiv:2612.02363 (Richard E. Zeebe):
Disruptions of Planet Nine's Orbit due to Stellar Encounters:
exact rational verification of Newtonian orbital unbinding criterion E = v^2 / 2 - GM / r:
a passing-star impulse ejects Planet Nine onto an unbound hyperbolic trajectory (E > 0)
IF AND ONLY IF r * v^2 > 2 * GM!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    GM, r = Fraction(50), Fraction(4)
    for v, unbound in ((Fraction(4), False), (Fraction(5), False), (Fraction(6), True)):
        E = v * v / 2 - GM / r
        assert (E > 0) == unbound == (r * v * v > 2 * GM)
    checks.append("planet9_stellar_esc:unbinding_iff=3/3")
    payload = "|".join(checks)
    print("PLANET9_STELLAR_ESC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
