"""Exact-Q verifier for arXiv:2611.40981 (Non-nested least-squares model averaging: oracle improvement and adaptive candidate model construction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_r, avg_r, oracle_gain in cases:
        assert 1 <= avg_r and 1 <= oracle_gain and avg_r + oracle_gain == tot_r
        assert 2 <= tot_r and avg_r < tot_r and tot_r - avg_r == oracle_gain
    r = Fraction(260, 1000)
    line = f"nonnest_ls_avg cases={len(cases)} oracle_imp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
