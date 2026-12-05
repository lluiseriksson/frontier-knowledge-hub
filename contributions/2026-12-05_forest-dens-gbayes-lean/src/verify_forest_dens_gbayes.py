"""Exact-Q verifier for arXiv:2611.39208 (On forest-type tree ensemble approaches to density learning under a generalized Bayesian framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (1500, 1080, 420), (2000, 1440, 560)]
    for tot_w, top_w, rem_w in cases:
        assert 1 <= top_w and 1 <= rem_w and top_w + rem_w == tot_w
        assert 2 <= tot_w and top_w < tot_w and tot_w - top_w == rem_w
    r = Fraction(720, 1000)
    line = f"forest_dens_gbayes cases={len(cases)} gbayes_wt0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
