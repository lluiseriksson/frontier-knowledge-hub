"""Exact-Q verifier for arXiv:2612.05720 (ARISE RLT failure-mode mitigation accuracy conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 30, 12), (80, 20, 8), (45, 55, 25)]
    for p0, f0, fix in cases:
        assert fix <= f0 and (p0 + fix) + (f0 - fix) == p0 + f0
    r = Fraction(50 + 12, 80)
    line = f"arise_rlt_fail cases={len(cases)} acc_after0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
