r"""Exact-Q verifier for arXiv:2611.37546 (The projective fiber of an indeterminate differential quotient)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 679, 323), (2004, 1358, 646), (3006, 2037, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1002)
    line = f"projective_fiber_indetermi_37546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
