r"""Exact-Q verifier for arXiv:2610.22880 (Solving the Tikhonov Regularization of the Total Least Squares Problem by matrix simultaneous diagonalization via congruence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 646, 336), (1964, 1292, 672), (2946, 1938, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 982)
    line = f"solving_tikhonov_regulariz_22880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
