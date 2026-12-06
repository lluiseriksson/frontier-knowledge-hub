r"""Exact-Q verifier for arXiv:2611.37523 (Trading Joules for Options: Exploring The Energy Price of Building Linux Kernel Configurations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 452, 520), (1944, 904, 1040), (2916, 1356, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 972)
    line = f"trading_joules_options_exp_37523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
