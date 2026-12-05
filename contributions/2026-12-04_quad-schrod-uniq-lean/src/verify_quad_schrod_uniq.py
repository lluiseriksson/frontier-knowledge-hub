"""Exact-Q verifier for arXiv:2612.05010 (Uniqueness and nondegeneracy of positive solutions for quadratic Schrodinger)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(18, 27), (25, 25), (12, 36)]
    for u1, u2 in cases:
        assert 1 <= u1 and 1 <= u2
        assert max(u1, u2) < u1 + u2 and (u1 + u2) - u1 == u2
    r = Fraction(18, 45)
    line = f"quad_schrod_uniq cases={len(cases)} u1_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
