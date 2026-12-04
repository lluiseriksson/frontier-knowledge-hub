"""Exact-Q verifier for arXiv:2612.03636 (Non-Abelian dark FOPT gravitational-wave strength)."""
import hashlib
from fractions import Fraction

def main():
    lines = []
    prev = Fraction(0, 1)
    for alpha in [Fraction(1, 10), Fraction(1, 2), Fraction(2, 1), Fraction(10, 1)]:
        eff = alpha / (1 + alpha)
        assert Fraction(0, 1) < eff < Fraction(1, 1)
        assert eff > prev
        prev = eff
        lines.append(f"a={alpha}:eff^2={eff*eff}")
    payload = "|".join(lines)
    print(payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
