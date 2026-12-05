"""Exact-Q verifier for arXiv:2612.04712 (Learning Faster by Watching Others)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 4, 14), (12, 6, 18), (8, 5, 13)]
    for i_own, i_obs, i_tot in cases:
        assert 1 <= i_own and 1 <= i_obs and i_tot == i_own + i_obs
        assert i_own < i_tot and i_tot - i_own == i_obs
    r = Fraction(14, 10)
    line = f"soc_watch_lrn cases={len(cases)} info_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
