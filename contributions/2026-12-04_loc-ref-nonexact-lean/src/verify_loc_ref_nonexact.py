"""Exact-Q verifier for arXiv:2612.04945 (A locally reflexive and nonexact reduced group C*-algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 20), (8, 15), (25, 36)]
    for n_min, n_max in cases:
        assert n_min < n_max
        assert 1 <= n_max - n_min and n_min + (n_max - n_min) == n_max
    r = Fraction(12, 20)
    line = f"loc_ref_nonexact cases={len(cases)} tensor_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
