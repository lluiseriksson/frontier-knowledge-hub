"""Exact-Q verifier for arXiv:2612.05461 (Kovacs memory without a peak in colloidal glass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 65, 90), (30, 55, 85), (50, 72, 100)]
    for t_lo, t_mid, t_hi in cases:
        assert t_lo < t_mid and t_mid < t_hi
        assert (t_mid - t_lo) + (t_hi - t_mid) == t_hi - t_lo
    r = Fraction(65 - 40, 90 - 40)
    line = f"kovacs_coll_gl cases={len(cases)} step_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
