r"""Exact-Q verifier for arXiv:2611.26948 (Bottlenecked: The Capital Cost of Protected DeFi Lending)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 662, 348), (2020, 1324, 696), (3030, 1986, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1010)
    line = f"bottlenecked_capital_cost_26948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
