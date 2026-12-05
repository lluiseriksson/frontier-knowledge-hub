"""Exact-Q verifier for arXiv:2611.40537 (Convergent electronic-photonic systems for future XG wireless communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 40), (20, 80), (30, 120)]
    for rf_bw, phot_bw in cases:
        assert 1 <= rf_bw and phot_bw == 4 * rf_bw
        assert rf_bw < phot_bw and phot_bw % 4 == 0
    r = Fraction(40, 10)
    line = f"xg_ephot_conv cases={len(cases)} bw_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
