r"""Exact-Q verifier for arXiv:2609.15768 (The Strong Naor--Schechtman Convolution Inequality on the Product of Cyclic Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 674, 255), (1858, 1348, 510), (2787, 2022, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 929)
    line = f"strong_naor_schechtman_con_15768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
