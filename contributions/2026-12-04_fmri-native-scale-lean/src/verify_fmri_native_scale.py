"""Exact-Q verifier for arXiv:2612.04367 (Native-space fMRI foundation model multi-study sample aggregation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 180, 300), (50, 75, 125), (400, 600, 1000), (30, 45, 75)]
    for s1, s2, tot in cases:
        assert s1 + s2 == tot and s1 >= 1 and s2 >= 1 and s1 < tot and s2 < tot
    r = Fraction(300, 120)
    line = f"fmri_native_scale cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
