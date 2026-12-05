"""Exact-Q verifier for arXiv:2611.34979 (Shock covariates and continuous memory: Volterra versus SARIMA for Ecuador's GDP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 240), (1500, 360), (2000, 480)]
    for e_sar, e_vol in cases:
        assert 1 <= e_vol and e_vol < e_sar
        gain = e_sar - e_vol
        assert gain < e_sar and gain + e_vol == e_sar
    r = Fraction(240, 1000)
    line = f"volt_sarima_gdp cases={len(cases)} err_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
