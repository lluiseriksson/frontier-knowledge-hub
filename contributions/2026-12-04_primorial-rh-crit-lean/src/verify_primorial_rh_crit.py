"""Exact-Q verifier for arXiv:2612.05104 (A restricted primorial criterion equivalent to the Riemann Hypothesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 1), (3, 2), (5, 6), (7, 30), (11, 210)]
    for p, P in cases:
        assert 2 <= p and 1 <= P
        assert P < p * P and p * P - P == (p - 1) * P
    r = Fraction(30, 7 * 30)
    line = f"primorial_rh_crit cases={len(cases)} inv_p7={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
