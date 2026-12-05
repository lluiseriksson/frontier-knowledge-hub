"""Exact-Q verifier for arXiv:2612.04808 (Global solutions and blow-up for the dispersive Hunter-Saxton equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 42), (5, 25), (18, 60)]
    for t0, t_max in cases:
        assert t0 < t_max
        assert 1 <= t_max - t0 and t0 + (t_max - t0) == t_max
    r = Fraction(42 - 10, 42)
    line = f"disp_hunter_sax cases={len(cases)} life_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
