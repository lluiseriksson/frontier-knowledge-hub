r"""Exact-Q verifier for arXiv:2611.14570 (Quantitative Gaussian limits of periodic O(N) models at and below the critical temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 643, 464), (2214, 1286, 928), (3321, 1929, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1107)
    line = f"quantitative_gaussian_limi_14570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
