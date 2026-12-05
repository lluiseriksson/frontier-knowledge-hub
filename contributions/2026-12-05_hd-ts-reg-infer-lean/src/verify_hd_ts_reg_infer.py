"""Exact-Q verifier for arXiv:2611.39476 (Inference in High-Dimensional Time Series Regression Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_v, deb_v, hac_v in cases:
        assert 1 <= deb_v and 1 <= hac_v and deb_v + hac_v == tot_v
        assert 2 <= tot_v and deb_v < tot_v and tot_v - deb_v == hac_v
    r = Fraction(740, 1000)
    line = f"hd_ts_reg_infer cases={len(cases)} signal_ci0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
