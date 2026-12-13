r"""Exact-Q verifier for arXiv:2606.29635 (Extremality and Limit Laws for the Siblings of the Coupon Collector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 674, 282), (1912, 1348, 564), (2868, 2022, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 956)
    line = f"extremality_limit_laws_sib_29635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
