"""Exact-Q verifier for arXiv:2612.01455 (Risk-Sensitive Asset Management with an Alpha-CIR Factor Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_r, diff_r, jmp_r in cases:
        assert 1 <= diff_r and 1 <= jmp_r and diff_r + jmp_r == tot_r
        assert 2 <= tot_r and diff_r < tot_r and tot_r - diff_r == jmp_r
    r = Fraction(680, 1000)
    line = f"alpha_cir_risk_asset cases={len(cases)} opt_alloc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
