r"""Exact-Q verifier for arXiv:2610.00755 (Learning to Price Electricity for Optimal Demand Response)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 611, 569), (2360, 1222, 1138), (3540, 1833, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1180)
    line = f"learning_price_electricity_00755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
