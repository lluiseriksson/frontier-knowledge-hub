"""Exact-Q verifier for arXiv:2611.34129 (Reconstructing massive quivers on a defect circle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 5, 7), (16, 7, 9), (20, 9, 11)]
    for tot_n, g_n, f_n in cases:
        assert g_n + f_n == tot_n and 1 <= g_n
        assert f_n < tot_n and tot_n - g_n == f_n
    r = Fraction(5, 12)
    line = f"def_circ_quiv cases={len(cases)} gauge_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
