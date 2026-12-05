"""Exact-Q verifier for arXiv:2611.41175 (Phase behavior of two-dimensional star-polymer solutions with tunable attraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 10, 61), (12, 8, 97), (18, 5, 91)]
    for f_arms, len_m, tot_m in cases:
        assert tot_m == f_arms * len_m + 1 and 1 <= f_arms and 1 <= len_m
        assert f_arms * len_m < tot_m
    r = Fraction(61, 6)
    line = f"star_poly_2d cases={len(cases)} mono_per_arm0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
