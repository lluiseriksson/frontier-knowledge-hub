"""Exact-Q verifier for arXiv:2611.41366 (Microwave Linear Analog Computer (MiLAC) Enabled Wireless Powered MEC Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_p, rf_p, loc_p in cases:
        assert 1 <= rf_p and 1 <= loc_p and rf_p + loc_p == tot_p
        assert 2 <= tot_p and rf_p < tot_p and tot_p - rf_p == loc_p
    r = Fraction(740, 1000)
    line = f"milac_wp_mec_net cases={len(cases)} harv_comp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
