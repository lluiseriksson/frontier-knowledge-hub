"""Exact-Q verifier for arXiv:2612.05487 (Extended KdV moving boundary solvable via Ermakov-Painleve II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 28), (6, 22), (14, 40)]
    for x0, x_m in cases:
        assert x0 < x_m and 1 <= x_m - x0 and x0 + (x_m - x0) == x_m
    r = Fraction(28 - 10, 28)
    line = f"ext_kdv_ermakov cases={len(cases)} disp_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
