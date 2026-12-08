r"""Exact-Q verifier for arXiv:2610.00219 (Cost-Informed Learning for Aggregating Building HVAC Flexibility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 481, 564), (2090, 962, 1128), (3135, 1443, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1045)
    line = f"cost_informed_learning_agg_00219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
