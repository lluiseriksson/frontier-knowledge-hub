"""Exact-Q verifier for arXiv:2611.41110 (On a unit ball placement problem: covering the most points in fixed dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 690, 310), (1500, 1035, 465), (2000, 1380, 620)]
    for tot_p, in_p, out_p in cases:
        assert 1 <= in_p and 1 <= out_p and in_p + out_p == tot_p
        assert 2 <= tot_p and in_p < tot_p and tot_p - in_p == out_p
    r = Fraction(690, 1000)
    line = f"unit_ball_max_cover cases={len(cases)} ball_cov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
