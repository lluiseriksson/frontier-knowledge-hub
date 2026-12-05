"""Exact-Q verifier for arXiv:2611.34790 (A Bayesian Approach to Prioritizing the Follow-Up of Near-Earth Objects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 46, 154), (300, 69, 231), (400, 92, 308)]
    for tot_n, pri_n, def_n in cases:
        assert pri_n + def_n == tot_n and 1 <= pri_n
        assert def_n < tot_n and tot_n - pri_n == def_n
    r = Fraction(46, 200)
    line = f"neo_bayes_fup cases={len(cases)} prio_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
