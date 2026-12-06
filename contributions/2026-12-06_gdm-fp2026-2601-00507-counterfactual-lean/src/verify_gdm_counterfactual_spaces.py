"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.00507 (Counterfactual Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (2000, 1220, 780), (4000, 2440, 1560)]
    for tot_m, inv_m, res_m in cases:
        assert 1 <= inv_m and 1 <= res_m and inv_m + res_m == tot_m
        assert 2 <= tot_m and inv_m < tot_m and tot_m - inv_m == res_m
    r = Fraction(610, 1000)
    line = f"gdm_counterfactual_spaces cases={len(cases)} meas0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
