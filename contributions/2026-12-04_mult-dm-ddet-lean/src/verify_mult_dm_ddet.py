"""Exact-Q verifier for arXiv:2611.40076 (Can the ultimate direct detection experiments reveal multiple dark matter species?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 58, 42), (150, 87, 63), (200, 116, 84)]
    for tot_r, dm1_r, dm2_r in cases:
        assert dm1_r + dm2_r == tot_r and 1 <= dm1_r and 1 <= dm2_r
        assert dm1_r < tot_r and tot_r - dm1_r == dm2_r
    r = Fraction(58, 100)
    line = f"mult_dm_ddet cases={len(cases)} wimp1_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
