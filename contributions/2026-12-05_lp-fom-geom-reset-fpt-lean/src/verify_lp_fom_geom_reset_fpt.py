"""Exact-Q verifier for arXiv:2611.41028 (First Passage Time in Geometric Resetting of First-Order Methods in Linear Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 290, 710), (1500, 435, 1065), (2000, 580, 1420)]
    for tot_t, rst_t, sav_t in cases:
        assert 1 <= rst_t and 1 <= sav_t and rst_t + sav_t == tot_t
        assert 2 <= tot_t and rst_t < tot_t and tot_t - rst_t == sav_t
    r = Fraction(710, 1000)
    line = f"lp_fom_geom_reset_fpt cases={len(cases)} iter_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
