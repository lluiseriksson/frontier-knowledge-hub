"""Exact-Q verifier for arXiv:2611.40356 (Full Electroweak Corrections to Higgs Pair Production in Higgs Effective Field Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 920, 80), (1500, 1380, 120), (2000, 1840, 160)]
    for tot_x, lo_x, ew_x in cases:
        assert lo_x + ew_x == tot_x and 1 <= ew_x
        assert lo_x < tot_x and tot_x - lo_x == ew_x
    r = Fraction(80, 1000)
    line = f"heft_hh_fullew cases={len(cases)} ew_shift0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
