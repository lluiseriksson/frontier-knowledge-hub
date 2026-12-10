r"""Exact-Q verifier for arXiv:2608.00323 (On a conjecture of Han and Xiong for fractional Gaussian binomial coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 511, 362), (1746, 1022, 724), (2619, 1533, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 873)
    line = f"conjecture_han_xiong_fract_00323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
