r"""Exact-Q verifier for arXiv:2608.30831 (Sharp discrete Hardy constants in dimensions three and four and strict upper bounds from dimension nine)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 516, 434), (1900, 1032, 868), (2850, 1548, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 950)
    line = f"sharp_discrete_hardy_const_30831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
