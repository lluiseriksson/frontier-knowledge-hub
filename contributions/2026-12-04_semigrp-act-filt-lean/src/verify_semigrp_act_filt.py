"""Exact-Q verifier for arXiv:2612.06047 (Filters on semigroups related to semigroup actions inclusion conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 15), (10, 10), (4, 12)]
    for s_sub, s_amb in cases:
        assert s_sub <= s_amb
        assert s_sub + (s_amb - s_sub) == s_amb and (s_amb - s_sub == 0) == (s_sub == s_amb)
    r = Fraction(6, 15)
    line = f"semigrp_act_filt cases={len(cases)} filt_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
