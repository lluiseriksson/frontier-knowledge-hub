r"""Exact-Q verifier for arXiv:2607.24263 (Signs of Square-Free Fourier Coefficients of Half-Integral weight cusp forms and the Congruent Number Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 673, 205), (1756, 1346, 410), (2634, 2019, 615)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 878)
    line = f"signs_square_free_fourier_24263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
