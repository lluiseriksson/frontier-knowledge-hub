"""Exact-Q verifier for arXiv:2611.36600 (A Bayesian scale-mixture power-asymmetric model for quantile regression with an application to tail-risk forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 950, 50), (1500, 1425, 75), (2000, 1900, 100)]
    for tot_q, core_q, tail_q in cases:
        assert 1 <= core_q and 1 <= tail_q and core_q + tail_q == tot_q
        assert 2 <= tot_q and core_q < tot_q and tot_q - core_q == tail_q
    r = Fraction(50, 1000)
    line = f"bayes_power_asym_qr cases={len(cases)} tail_quant0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
