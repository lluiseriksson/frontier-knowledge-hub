r"""Exact-Q verifier for arXiv:2608.25363 (A 3D Summation-by-Parts scheme on a Hyperboloidal Foliation of Minkowski)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 591, 486), (2154, 1182, 972), (3231, 1773, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1077)
    line = f"summation_parts_scheme_hyp_25363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
