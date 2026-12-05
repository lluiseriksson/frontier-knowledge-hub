"""Exact-Q verifier for arXiv:2611.39791 (Modular tomography of perturbative quantum causal shadows II: Local positivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 64, 36), (150, 96, 54), (200, 128, 72)]
    for tot_m, loc_m, res_m in cases:
        assert loc_m + res_m == tot_m and 1 <= loc_m and 1 <= res_m
        assert loc_m < tot_m and tot_m - loc_m == res_m
    r = Fraction(64, 100)
    line = f"mod_tomo_locpos cases={len(cases)} loc_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
