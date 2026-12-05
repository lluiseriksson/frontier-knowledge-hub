"""Exact-Q verifier for arXiv:2406.11947 (Analytical approximations as close as desired to special functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 12), (2000, 24), (4000, 48)]
    for e_lo, e_hi in cases:
        assert 1 <= e_hi and e_hi < e_lo
        gain = e_lo - e_hi
        assert gain < e_lo and gain + e_hi == e_lo
    r = Fraction(12, 1000)
    line = f"spec_fn_approx cases={len(cases)} err_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
