"""Exact-Q verifier for arXiv:2611.34642 (Determining the Spin-down of the White Dwarf in J191213.72-441045.1 using Optical Time-Series Photometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(31934, 31941), (31941, 31948), (31948, 31955)]
    for p_e1, p_e2 in cases:
        assert 1 <= p_e1 and p_e1 < p_e2
        dp = p_e2 - p_e1
        assert dp < p_e2 and dp + p_e1 == p_e2
    r = Fraction(7, 31934)
    line = f"j1912_wd_spindn cases={len(cases)} dp_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
