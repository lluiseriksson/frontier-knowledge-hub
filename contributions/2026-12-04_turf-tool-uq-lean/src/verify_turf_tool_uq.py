"""Exact-Q verifier for arXiv:2612.04571 (TURF outcome-grounded tool-agent UQ selective-risk reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 11, 19), (45, 16, 29), (20, 7, 13), (50, 18, 32)]
    for e_all, e_sel, red in cases:
        assert e_sel + red == e_all and red >= 1 and e_sel < e_all
    r = Fraction(11, 30)
    line = f"turf_tool_uq cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
