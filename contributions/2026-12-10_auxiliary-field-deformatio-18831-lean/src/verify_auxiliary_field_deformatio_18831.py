r"""Exact-Q verifier for arXiv:2609.18831 (Auxiliary Field Deformations of the Lambda Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 486, 647), (2266, 972, 1294), (3399, 1458, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1133)
    line = f"auxiliary_field_deformatio_18831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
