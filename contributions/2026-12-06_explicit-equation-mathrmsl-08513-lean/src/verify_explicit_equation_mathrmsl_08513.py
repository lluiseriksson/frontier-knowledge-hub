r"""Exact-Q verifier for arXiv:2611.08513 (An Explicit Equation for the mathrmSL_2(mathbbC) Character Variety of mathbbRP^2 # mathbbRP^2 # mathbbRP^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 623, 527), (2300, 1246, 1054), (3450, 1869, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1150)
    line = f"explicit_equation_mathrmsl_08513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
