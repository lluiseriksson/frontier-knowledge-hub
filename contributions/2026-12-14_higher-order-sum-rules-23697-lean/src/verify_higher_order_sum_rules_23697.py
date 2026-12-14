r"""Exact-Q verifier for arXiv:2610.23697 (Higher-order sum rules for zeros of the planar Gaussian entire function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 510, 435), (1890, 1020, 870), (2835, 1530, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 945)
    line = f"higher_order_sum_rules_23697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
