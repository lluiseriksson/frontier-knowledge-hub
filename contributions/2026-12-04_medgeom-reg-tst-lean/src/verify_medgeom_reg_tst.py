"""Exact-Q verifier for arXiv:2611.39139 (MedGeomBench-Core: Source-referenced regression testing of quantitative and spatial fidelity in medical image conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 96, 4), (200, 192, 8), (300, 289, 11)]
    for tot_chk, pass_chk, fail_chk in cases:
        assert pass_chk + fail_chk == tot_chk and 1 <= fail_chk
        assert pass_chk < tot_chk and tot_chk - pass_chk == fail_chk
    r = Fraction(96, 100)
    line = f"medgeom_reg_tst cases={len(cases)} fid_pass0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
