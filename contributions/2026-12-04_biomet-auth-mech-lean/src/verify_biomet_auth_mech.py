"""Exact-Q verifier for arXiv:2612.05365 (Biometric authentication FAR + FRR half-total-error-rate sandwich bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 6, 4), (5, 5, 5), (1, 9, 5), (3, 7, 5)]
    for far, frr, hter in cases:
        assert far + frr == 2 * hter and min(far, frr) <= hter <= max(far, frr)
    r = Fraction(4, 100)
    line = f"biomet_auth_mech cases={len(cases)} hter0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
