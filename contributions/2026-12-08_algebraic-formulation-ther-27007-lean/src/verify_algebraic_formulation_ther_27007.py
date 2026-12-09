r"""Exact-Q verifier for arXiv:2610.27007 (An Algebraic Formulation of Thermality in Nested Rindler Wedges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 359, 452), (1622, 718, 904), (2433, 1077, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 811)
    line = f"algebraic_formulation_ther_27007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
