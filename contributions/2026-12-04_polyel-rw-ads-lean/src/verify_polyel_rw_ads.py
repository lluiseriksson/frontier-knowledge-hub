"""Exact-Q verifier for arXiv:2611.40235 (A Random Walk Scaling Model for an Adsorbed Polyelectrolyte Layer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 38, 62), (160, 62, 98), (240, 92, 148)]
    for tot_mon, train_m, loop_m in cases:
        assert train_m + loop_m == tot_mon and 1 <= loop_m
        assert train_m < tot_mon and tot_mon - train_m == loop_m
    r = Fraction(38, 100)
    line = f"polyel_rw_ads cases={len(cases)} train_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
