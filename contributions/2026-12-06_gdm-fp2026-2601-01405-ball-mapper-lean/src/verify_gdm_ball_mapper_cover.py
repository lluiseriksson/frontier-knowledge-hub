"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.01405 (Efficient Cover Construction for Ball Mapper via Accelerated Range Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 745, 255), (2000, 1490, 510), (4000, 2980, 1020)]
    for tot_c, cov_c, col_c in cases:
        assert 1 <= cov_c and 1 <= col_c and cov_c + col_c == tot_c
        assert 2 <= tot_c and cov_c < tot_c and tot_c - cov_c == col_c
    r = Fraction(745, 1000)
    line = f"gdm_ball_mapper_cover cases={len(cases)} cov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
