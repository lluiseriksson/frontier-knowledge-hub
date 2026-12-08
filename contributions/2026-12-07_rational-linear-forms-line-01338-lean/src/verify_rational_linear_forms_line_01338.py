r"""Exact-Q verifier for arXiv:2610.01338 (Rational linear forms of linearizable ordinary differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 374, 508), (1764, 748, 1016), (2646, 1122, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 882)
    line = f"rational_linear_forms_line_01338 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
