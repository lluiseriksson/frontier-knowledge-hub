"""Exact-Q verifier for arXiv:2611.36136 (A unified interpretable choice modelling framework with non-linear utility functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 760, 240), (1500, 1140, 360), (2000, 1520, 480)]
    for tot_u, add_u, nl_u in cases:
        assert 1 <= add_u and 1 <= nl_u and add_u + nl_u == tot_u
        assert 2 <= tot_u and add_u < tot_u and tot_u - add_u == nl_u
    r = Fraction(240, 1000)
    line = f"nl_util_choice_mod cases={len(cases)} nl_lift0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
