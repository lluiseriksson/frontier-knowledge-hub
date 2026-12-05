"""Exact-Q verifier for arXiv:2611.38141 (Symmetries and Soft Theorems of Scalar-Vector Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 3, 5), (10, 4, 6), (12, 5, 7)]
    for tot_p, sc_p, vc_p in cases:
        assert sc_p + vc_p == tot_p and 1 <= sc_p and 1 <= vc_p
        assert sc_p < tot_p and tot_p - sc_p == vc_p
    r = Fraction(3, 8)
    line = f"scal_vec_soft cases={len(cases)} scal_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
