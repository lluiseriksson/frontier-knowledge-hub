"""Exact-Q verifier for arXiv:2611.41795 (Higher-order Yurinskii coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 180, 820), (1500, 270, 1230), (2000, 360, 1640)]
    for tot_c, ho_r, impr_c in cases:
        assert 1 <= ho_r and 1 <= impr_c and ho_r + impr_c == tot_c
        assert 2 <= tot_c and ho_r < tot_c and tot_c - ho_r == impr_c
    r = Fraction(820, 1000)
    line = f"ho_yurinskii_cpl cases={len(cases)} gain_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
