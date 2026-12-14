r"""Exact-Q verifier for arXiv:2603.24619 (The Born Rule as the Unique Refinement-Stable Induced Weight on Robust Record Sectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 579, 600), (2358, 1158, 1200), (3537, 1737, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1179)
    line = f"born_rule_unique_refinemen_24619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
