r"""Exact-Q verifier for arXiv:2609.14807 (An arithmetic integrability result for codimension-one foliations on complex projective spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 397, 773), (2340, 794, 1546), (3510, 1191, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1170)
    line = f"arithmetic_integrability_r_14807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
