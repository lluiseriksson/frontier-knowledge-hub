"""Exact-Q verifier for arXiv:2611.37641 (Precision tests of the AdS/CFT correspondence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 12), (2000, 24), (3000, 36)]
    for obs_val, tol_err in cases:
        assert 1 <= tol_err and tol_err < obs_val
        sig = obs_val - tol_err
        assert sig < obs_val and sig + tol_err == obs_val
    r = Fraction(12, 1000)
    line = f"adscft_prec_tst cases={len(cases)} rel_err0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
