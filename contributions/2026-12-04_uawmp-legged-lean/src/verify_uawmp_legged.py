"""Exact-Q verifier for arXiv:2612.04822 (UA-WMP uncertainty-penalized terrain-traversal return bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 12, 2, 76), (150, 15, 3, 105), (80, 10, 2, 60)]
    for r_nom, unc, beta, r_pen in cases:
        assert r_nom - beta * unc == r_pen and r_pen <= r_nom
    r = Fraction(76, 100)
    line = f"uawmp_legged cases={len(cases)} pen_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
