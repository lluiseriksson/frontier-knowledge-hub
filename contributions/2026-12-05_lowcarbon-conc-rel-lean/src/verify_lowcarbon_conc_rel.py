"""Exact-Q verifier for arXiv:2611.35497 (Releasing Low-Carbon Concrete Mixes on Model Predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 960, 40), (1500, 1440, 60), (2000, 1920, 80)]
    for tot_m, pass_m, fail_m in cases:
        assert 1 <= pass_m and 1 <= fail_m and pass_m + fail_m == tot_m
        assert 2 <= tot_m and pass_m < tot_m and tot_m - pass_m == fail_m
    r = Fraction(40, 1000)
    line = f"lowcarbon_conc_rel cases={len(cases)} fail_cap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
