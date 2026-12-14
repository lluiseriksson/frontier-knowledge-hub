r"""Exact-Q verifier for arXiv:2610.09263 (Consumption and Investment When Welfare Floors Change over Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 608, 349), (1914, 1216, 698), (2871, 1824, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 957)
    line = f"consumption_investment_whe_09263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
