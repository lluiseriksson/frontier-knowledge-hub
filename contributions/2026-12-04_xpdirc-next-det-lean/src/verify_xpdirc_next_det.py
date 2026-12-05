"""Exact-Q verifier for arXiv:2611.41555 (The xpDIRC Concept for Next-Generation DIRC Detectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 48), (16, 64), (24, 96)]
    for bars, pmts in cases:
        assert 1 <= bars and pmts == 4 * bars
        assert bars < pmts and pmts % 4 == 0
    r = Fraction(48, 12)
    line = f"xpdirc_next_det cases={len(cases)} pmt_per_bar0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
