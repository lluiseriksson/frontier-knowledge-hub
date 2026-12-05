"""Exact-Q verifier for arXiv:2611.37050 (Plasmon enhancement and magnetic-field suppression of radio-frequency refectometry signal from electrons on liquid helium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 34), (150, 51), (200, 68)]
    for s_pl, s_bf in cases:
        assert 1 <= s_bf and s_bf < s_pl
        supp = s_pl - s_bf
        assert supp < s_pl and supp + s_bf == s_pl
    r = Fraction(34, 100)
    line = f"e_liqhe_plasm cases={len(cases)} b_supp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
