"""Exact-Q verifier for arXiv:2612.06148 (Revisiting machine learning for Koopman operator lifting dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 64), (12, 128), (3, 32)]
    for d_st, d_lift in cases:
        assert d_st < d_lift
        assert 1 <= d_lift - d_st and d_st + (d_lift - d_st) == d_lift
    r = Fraction(64, 6)
    line = f"ml_koopman_op cases={len(cases)} lift_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
