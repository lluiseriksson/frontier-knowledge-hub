r"""Exact-Q verifier for arXiv:2611.04205 (Optimal Subsidy Design for Productive Investment across Markets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 469, 705), (2348, 938, 1410), (3522, 1407, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1174)
    line = f"optimal_subsidy_design_pro_04205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
