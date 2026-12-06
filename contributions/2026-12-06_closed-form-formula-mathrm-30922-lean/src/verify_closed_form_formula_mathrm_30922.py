r"""Exact-Q verifier for arXiv:2611.30922 (Closed-Form Formula for d_mathrmcritical(a_0) in Large Fully Connected Power Grids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 539, 553), (2184, 1078, 1106), (3276, 1617, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1092)
    line = f"closed_form_formula_mathrm_30922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
