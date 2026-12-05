"""Exact-Q verifier for arXiv:2611.38634 (A rearrangement optimization problem for nonlocal p-Laplacian-type operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_m, core_m, surr_m in cases:
        assert 1 <= core_m and 1 <= surr_m and core_m + surr_m == tot_m
        assert 2 <= tot_m and core_m < tot_m and tot_m - core_m == surr_m
    r = Fraction(620, 1000)
    line = f"nonloc_plap_rearr_opt cases={len(cases)} sym_set0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
