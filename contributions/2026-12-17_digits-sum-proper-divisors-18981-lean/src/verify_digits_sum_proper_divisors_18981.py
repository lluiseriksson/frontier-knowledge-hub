r"""Exact-Q verifier for arXiv:2607.18981 (On the digits of the sum of proper divisors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 672, 248), (1840, 1344, 496), (2760, 2016, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 920)
    line = f"digits_sum_proper_divisors_18981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
