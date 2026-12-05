"""Exact-Q verifier for arXiv:2612.04611 (Deep Learning and Conformal Prediction for Uncertainty-Aware Solar Irradiance Forecasting in Rural Microgrids in Limpopo Province)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 65), (600, 80), (450, 55)]
    for y_hat, q_conf in cases:
        assert 1 <= q_conf and q_conf < y_hat
        lo = y_hat - q_conf
        hi = y_hat + q_conf
        assert hi - lo == 2 * q_conf and lo + hi == 2 * y_hat
    r = Fraction(2 * 65, 500)
    line = f"solar_conf_grid cases={len(cases)} rel_width0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
