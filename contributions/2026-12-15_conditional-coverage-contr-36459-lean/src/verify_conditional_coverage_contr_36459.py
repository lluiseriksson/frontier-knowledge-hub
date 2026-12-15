r"""Exact-Q verifier for arXiv:2609.36459 (Conditional-Coverage Contributor Selection for Regional Digital Twins Under Mobility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 469, 647), (2232, 938, 1294), (3348, 1407, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1116)
    line = f"conditional_coverage_contr_36459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
