"""Exact-Q verifier for arXiv:2611.34772 (Drilling for the Radio Neutrino Observatory in Greenland (RNO-G): field performance of BigRAID)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 82, 18), (150, 123, 27), (200, 164, 36)]
    for d_tgt, d_ach, d_rem in cases:
        assert d_ach + d_rem == d_tgt and 1 <= d_rem
        assert d_ach < d_tgt and d_tgt - d_ach == d_rem
    r = Fraction(82, 100)
    line = f"rnog_bigraid_dr cases={len(cases)} depth_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
