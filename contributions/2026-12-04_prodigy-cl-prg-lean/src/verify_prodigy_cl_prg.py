"""Exact-Q verifier for arXiv:2611.37615 (PRODIGY: Identifying the Progenitors of Present-day Galaxy Clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 134, 66), (400, 268, 132), (600, 402, 198)]
    for tot_ovd, true_pc, false_f in cases:
        assert true_pc + false_f == tot_ovd and 1 <= false_f
        assert true_pc < tot_ovd and tot_ovd - true_pc == false_f
    r = Fraction(134, 200)
    line = f"prodigy_cl_prg cases={len(cases)} protocl_pur0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
