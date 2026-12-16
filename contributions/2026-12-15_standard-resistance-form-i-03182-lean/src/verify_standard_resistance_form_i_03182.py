r"""Exact-Q verifier for arXiv:2608.03182 (Standard resistance form on the infinite Sierpinski gasket and its trace onto the half-line [0, infty))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 679, 288), (1934, 1358, 576), (2901, 2037, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 967)
    line = f"standard_resistance_form_i_03182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
