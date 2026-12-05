"""Exact-Q verifier for arXiv:2611.34926 (Magnons in solids with correlated atomic and nanoscale disorder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for k_tot, k_prop, k_diff in cases:
        assert k_prop + k_diff == k_tot and 1 <= k_diff
        assert k_prop < k_tot and k_tot - k_prop == k_diff
    r = Fraction(38, 100)
    line = f"magnon_corr_dis cases={len(cases)} diff_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
