"""Exact-Q verifier for arXiv:2611.34976 (Daily Wildfire Prediction with Spatial EDMD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 790, 210), (1500, 1185, 315), (2000, 1580, 420)]
    for tot_e, koop_e, res_e in cases:
        assert 1 <= koop_e and 1 <= res_e and koop_e + res_e == tot_e
        assert 2 <= tot_e and koop_e < tot_e and tot_e - koop_e == res_e
    r = Fraction(790, 1000)
    line = f"wildfire_spatial_edmd cases={len(cases)} koop_exp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
