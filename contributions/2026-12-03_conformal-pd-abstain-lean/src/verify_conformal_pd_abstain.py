"""Exact-Q verifier for arXiv:2612.00401 (OpenNeuroPD conformal abstention risk bound)."""
import hashlib
from fractions import Fraction

def main():
    e_pred, n_pred = 4, 80     # 5% selective error on confident PD predictions
    e_abs, n_abs = 11, 20      # 55% error on NDD mimics if forced to classify
    sel_err = Fraction(e_pred, n_pred)
    full_err = Fraction(e_pred + e_abs, n_pred + n_abs)
    assert sel_err < full_err
    assert e_pred * n_abs < e_abs * n_pred
    line = f"sel_err={sel_err} full_err={full_err} coverage={Fraction(n_pred, n_pred + n_abs)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
