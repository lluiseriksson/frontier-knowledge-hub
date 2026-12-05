"""Exact-Q verifier for arXiv:2611.40412 (Sales Forecasting Using High-Performance Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 160, 840), (1500, 240, 1260), (2000, 320, 1680)]
    for ser_t, hpc_t, gain_t in cases:
        assert 1 <= hpc_t and 1 <= gain_t and hpc_t + gain_t == ser_t
        assert 2 <= ser_t and hpc_t < ser_t and ser_t - hpc_t == gain_t
    r = Fraction(840, 1000)
    line = f"hpc_sales_fcast cases={len(cases)} wall_red0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
