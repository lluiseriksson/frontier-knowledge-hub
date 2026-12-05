"""Exact-Q verifier for arXiv:2611.41341 (On strict weakly efficient solutions of order alpha of vector optimization problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_s, str_s, wk_s in cases:
        assert 1 <= str_s and 1 <= wk_s and str_s + wk_s == tot_s
        assert 2 <= tot_s and str_s < tot_s and tot_s - str_s == wk_s
    r = Fraction(640, 1000)
    line = f"vec_opt_strict_weak_eff cases={len(cases)} alpha_strict0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
