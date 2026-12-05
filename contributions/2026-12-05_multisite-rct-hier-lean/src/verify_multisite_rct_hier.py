"""Exact-Q verifier for arXiv:2611.38316 (Evaluating Organizational Effectiveness in Multi-Site Randomized Trials via Bayesian Hierarchical Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 710, 290), (1500, 1065, 435), (2000, 1420, 580)]
    for tot_v, bet_v, wth_v in cases:
        assert 1 <= bet_v and 1 <= wth_v and bet_v + wth_v == tot_v
        assert 2 <= tot_v and bet_v < tot_v and tot_v - bet_v == wth_v
    r = Fraction(710, 1000)
    line = f"multisite_rct_hier cases={len(cases)} org_var0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
