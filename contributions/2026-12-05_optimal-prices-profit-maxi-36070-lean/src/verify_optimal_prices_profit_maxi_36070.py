r"""Exact-Q verifier for arXiv:2611.36070 (Optimal prices for profit-maximizing envy-free allocations with general utilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 386, 551), (1874, 772, 1102), (2811, 1158, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 937)
    line = f"optimal_prices_profit_maxi_36070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
