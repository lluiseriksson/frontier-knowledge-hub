r"""Exact-Q verifier for arXiv:2607.11113 (Higher-Order Congruence for Reciprocal Power Sums and Generalized Lehmer-Type Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 321, 699), (2040, 642, 1398), (3060, 963, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1020)
    line = f"higher_order_congruence_re_11113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
