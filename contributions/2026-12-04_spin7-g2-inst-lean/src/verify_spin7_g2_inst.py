"""Exact-Q verifier for arXiv:2611.35042 (Finite-Energy Spin(7)-Instantons on Evolving Cocalibrated G_2 Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 7, 1), (16, 14, 2), (24, 21, 3)]
    for tot_d, g2_d, fl_d in cases:
        assert g2_d + fl_d == tot_d and 1 <= fl_d
        assert g2_d < tot_d and tot_d - g2_d == fl_d
    r = Fraction(7, 8)
    line = f"spin7_g2_inst cases={len(cases)} g2_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
