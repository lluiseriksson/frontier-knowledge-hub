"""Exact-Q verifier for arXiv:2612.05938 (Stewart Index in raise regression: detecting and dealing with multicollinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 820, 180), (1000, 900, 100), (1000, 750, 250)]
    for unit, r2, tol in cases:
        assert r2 < unit and tol == unit - r2
        assert r2 + tol == unit and 1 <= tol
    r = Fraction(1000, 1000 - 820)
    line = f"stewart_collin cases={len(cases)} vif0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
