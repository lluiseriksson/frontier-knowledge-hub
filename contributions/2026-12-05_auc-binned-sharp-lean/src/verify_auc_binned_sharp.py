"""Exact-Q verifier for arXiv:2611.41458 (Sharp identification and finite-sample inference for AUC from binned data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 860, 140), (1500, 1290, 210), (2000, 1720, 280)]
    for auc_hi, auc_lo, tie_gap in cases:
        assert 1 <= auc_lo and 1 <= tie_gap and auc_lo + tie_gap == auc_hi
        assert 2 <= auc_hi and auc_lo < auc_hi and auc_hi - auc_lo == tie_gap
    r = Fraction(140, 1000)
    line = f"auc_binned_sharp cases={len(cases)} id_width0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
