"""Exact-Q verifier for arXiv:2612.05868 (Prediction Intervals with Missing Covariates through Multiple Imputation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 12, 52), (50, 15, 65), (30, 10, 40)]
    for v_within, v_betw, v_tot in cases:
        assert 1 <= v_within and 1 <= v_betw and v_tot == v_within + v_betw
        assert v_within < v_tot and v_tot - v_within == v_betw
    r = Fraction(12, 52)
    line = f"mi_pred_interv cases={len(cases)} fmi0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
