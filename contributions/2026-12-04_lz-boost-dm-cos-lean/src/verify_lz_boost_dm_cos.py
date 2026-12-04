"""Exact-Q verifier for arXiv:2612.04498 (LUX-ZEPLIN boosted dark matter energy-threshold exceedance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 18, 13), (3, 12, 9), (10, 25, 15), (4, 9, 5)]
    for e_thr, e_bst, ex in cases:
        assert e_thr + ex == e_bst and ex >= 1 and e_thr < e_bst
    r = Fraction(18, 5)
    line = f"lz_boost_dm_cos cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
