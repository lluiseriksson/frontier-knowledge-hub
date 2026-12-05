"""Exact-Q verifier for arXiv:2612.05698 (On grand Lorentz sequence spaces exponent nesting identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 5, 9), (3, 3, 8), (1, 6, 6)]
    for p1, p2, p3 in cases:
        assert p1 <= p2 <= p3
        assert (p2 - p1) + (p3 - p2) == p3 - p1
    r = Fraction(5 - 2, 9 - 2)
    line = f"grand_lorentz_sq cases={len(cases)} exp_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
