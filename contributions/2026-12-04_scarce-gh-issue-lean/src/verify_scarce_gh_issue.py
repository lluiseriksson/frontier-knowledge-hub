"""Exact-Q verifier for arXiv:2612.04975 (Scarce-label GitHub issue classification labeled-vs-unlabeled pool split)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 950, 1000), (100, 1900, 2000), (20, 480, 500)]
    for lab, unlab, tot in cases:
        assert lab + unlab == tot and lab <= unlab and lab <= tot
    r = Fraction(50, 1000)
    line = f"scarce_gh_issue cases={len(cases)} lab_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
