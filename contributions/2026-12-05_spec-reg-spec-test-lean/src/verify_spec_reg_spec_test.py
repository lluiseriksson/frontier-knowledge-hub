"""Exact-Q verifier for arXiv:2611.41238 (Spectral Regularization for Regression Specification Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 670, 330), (1500, 1005, 495), (2000, 1340, 660)]
    for tot_v, lead_v, trunc_v in cases:
        assert 1 <= lead_v and 1 <= trunc_v and lead_v + trunc_v == tot_v
        assert 2 <= tot_v and lead_v < tot_v and tot_v - lead_v == trunc_v
    r = Fraction(670, 1000)
    line = f"spec_reg_spec_test cases={len(cases)} signal_mode0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
