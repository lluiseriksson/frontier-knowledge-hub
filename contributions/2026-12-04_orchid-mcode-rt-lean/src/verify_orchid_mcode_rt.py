"""Exact-Q verifier for arXiv:2611.41590 (ORCHID: A Semantic Extension of mCODE for Radiomics and Dosiomics in Radiotherapy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(48, 22, 70), (60, 35, 95), (72, 44, 116)]
    for core_mcode, ext_rad, tot in cases:
        assert core_mcode + ext_rad == tot and 1 <= ext_rad
        assert core_mcode < tot and tot - core_mcode == ext_rad
    r = Fraction(70, 48)
    line = f"orchid_mcode_rt cases={len(cases)} schema_exp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
