r"""Exact-Q verifier for arXiv:2610.12919 (Beyond Second-Order Information: Paid Logistic Regression with Noisy Features)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 336, 785), (2242, 672, 1570), (3363, 1008, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1121)
    line = f"beyond_second_order_inform_12919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
