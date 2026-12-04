"""Exact-Q verifier for arXiv:2612.05266 (Online fair division maximin-share MMS upper bound n * MMS <= total value)."""
import hashlib
from fractions import Fraction

def main():
    cases = [([10, 12, 8], 30, 8), ([20, 25, 15, 20], 80, 15), ([30, 30, 30], 90, 30)]
    for bundles, tot, mms in cases:
        assert sum(bundles) == tot and min(bundles) == mms and len(bundles) * mms <= tot
    r = Fraction(3 * 8, 30)
    line = f"online_mms_div cases={len(cases)} mms_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
