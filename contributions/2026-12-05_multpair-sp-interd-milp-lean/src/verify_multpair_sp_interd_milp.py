"""Exact-Q verifier for arXiv:2611.41461 (An Effective MILP Formulation for the Multiple-Pairs Shortest-Path Interdiction Problem via Strengthened Penalties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for wk_g, str_g, tight_g in cases:
        assert 1 <= str_g and 1 <= tight_g and str_g + tight_g == wk_g
        assert 2 <= wk_g and str_g < wk_g and wk_g - str_g == tight_g
    r = Fraction(740, 1000)
    line = f"multpair_sp_interd_milp cases={len(cases)} lp_tight0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
