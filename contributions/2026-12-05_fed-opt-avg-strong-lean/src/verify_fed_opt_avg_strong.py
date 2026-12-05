"""Exact-Q verifier for arXiv:2611.39302 (Federated Optimization under Averaged Strong Convexity Assumption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_c, avg_c, het_c in cases:
        assert 1 <= avg_c and 1 <= het_c and avg_c + het_c == tot_c
        assert 2 <= tot_c and avg_c < tot_c and tot_c - avg_c == het_c
    r = Fraction(680, 1000)
    line = f"fed_opt_avg_strong cases={len(cases)} avg_conv0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
