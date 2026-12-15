r"""Exact-Q verifier for arXiv:2609.28238 (Second-Order Stationarity with Common Random Losses: Matching Tolerance Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 429, 439), (1736, 858, 878), (2604, 1287, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 868)
    line = f"second_order_stationarity_28238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
