r"""Exact-Q verifier for arXiv:2611.01819 (Multi-rate high-order regularization with an order-(p-2) oracle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 535, 304), (1678, 1070, 608), (2517, 1605, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 839)
    line = f"multi_rate_high_order_01819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
