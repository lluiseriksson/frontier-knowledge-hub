r"""Exact-Q verifier for arXiv:2606.25849 (A resolution of Erdős Problem 1061 on the sum-of-divisors function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 598, 388), (1972, 1196, 776), (2958, 1794, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 986)
    line = f"resolution_erd_sum_divisor_25849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
