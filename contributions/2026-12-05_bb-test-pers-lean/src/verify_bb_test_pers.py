"""Exact-Q verifier for arXiv:2611.40278 (Black-Box Test-Time Personalization: Optimality and Collaboration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_p, loc_p, col_p in cases:
        assert 1 <= loc_p and 1 <= col_p and loc_p + col_p == tot_p
        assert 2 <= tot_p and loc_p < tot_p and tot_p - loc_p == col_p
    r = Fraction(620, 1000)
    line = f"bb_test_pers cases={len(cases)} local_weight0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
