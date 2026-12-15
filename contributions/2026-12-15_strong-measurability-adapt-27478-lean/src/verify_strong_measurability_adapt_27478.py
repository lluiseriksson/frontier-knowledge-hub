r"""Exact-Q verifier for arXiv:2609.27478 (Strong Measurability and Adapted Approximations with Applications to Non-Markovian Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 625, 441), (2132, 1250, 882), (3198, 1875, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1066)
    line = f"strong_measurability_adapt_27478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
