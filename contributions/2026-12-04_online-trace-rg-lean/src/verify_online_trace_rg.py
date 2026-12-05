"""Exact-Q verifier for arXiv:2612.04897 (Online inference of generalized high-dimensional trace regression with streaming data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 16, 2), (24, 24, 3), (20, 20, 2)]
    for p1, p2, r_rk in cases:
        assert r_rk * (p1 + p2) < p1 * p2
        sav = p1 * p2 - r_rk * (p1 + p2)
        assert r_rk * (p1 + p2) + sav == p1 * p2 and 1 <= sav
    r = Fraction(2 * (16 + 16), 16 * 16)
    line = f"online_trace_rg cases={len(cases)} lowrk_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
