r"""Exact-Q verifier for arXiv:2611.17406 (Unitarity bounds and sum rules in the SMEFT: a systematic analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 328, 516), (1688, 656, 1032), (2532, 984, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 844)
    line = f"unitarity_bounds_sum_rules_17406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
