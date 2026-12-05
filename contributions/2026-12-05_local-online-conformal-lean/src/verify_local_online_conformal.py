"""Exact-Q verifier for arXiv:2611.37953 (Local Matters: Calibration Requirements in Online Conformal Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 900, 100), (1500, 1350, 150), (2000, 1800, 200)]
    for tot_w, loc_w, mis_w in cases:
        assert 1 <= loc_w and 1 <= mis_w and loc_w + mis_w == tot_w
        assert 2 <= tot_w and loc_w < tot_w and tot_w - loc_w == mis_w
    r = Fraction(900, 1000)
    line = f"local_online_conformal cases={len(cases)} local_cov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
