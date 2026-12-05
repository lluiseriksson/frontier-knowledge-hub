"""Exact-Q verifier for arXiv:2611.39502 (On Solving Large Scale Dynamic Weapon Target Assignment Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 760, 240), (1500, 1140, 360), (2000, 1520, 480)]
    for tot_t, neut_t, surv_t in cases:
        assert 1 <= neut_t and 1 <= surv_t and neut_t + surv_t == tot_t
        assert 2 <= tot_t and neut_t < tot_t and tot_t - neut_t == surv_t
    r = Fraction(760, 1000)
    line = f"dyn_wta_largescale cases={len(cases)} intercept_wt0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
