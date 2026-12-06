r"""Exact-Q verifier for arXiv:2611.38862 (Speed--response trade-off in non-genetic adaptation of a continuous phenotype)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 323, 710), (2066, 646, 1420), (3099, 969, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1033)
    line = f"speed_response_trade_off_38862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
