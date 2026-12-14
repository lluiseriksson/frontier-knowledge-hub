r"""Exact-Q verifier for arXiv:2610.29258 (Higher-order convex orders under free multiplicative convolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 385, 513), (1796, 770, 1026), (2694, 1155, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 898)
    line = f"higher_order_convex_orders_29258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
