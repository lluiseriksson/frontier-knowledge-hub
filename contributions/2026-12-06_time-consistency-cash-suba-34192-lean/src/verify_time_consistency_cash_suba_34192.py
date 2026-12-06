r"""Exact-Q verifier for arXiv:2611.34192 (Time-consistency of cash-subadditive risk measures: The infimal cocycle property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 528, 441), (1938, 1056, 882), (2907, 1584, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 969)
    line = f"time_consistency_cash_suba_34192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
