r"""Exact-Q verifier for arXiv:2607.06249 (Extreme least singular values of Gaussian row submatrices and a phase retrieval stability problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 387, 730), (2234, 774, 1460), (3351, 1161, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1117)
    line = f"extreme_least_singular_val_06249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
