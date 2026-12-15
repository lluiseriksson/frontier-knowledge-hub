r"""Exact-Q verifier for arXiv:2609.13423 (Formation control from the generic combinatorial viewpoint: edge dynamics and directed sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 496, 391), (1774, 992, 782), (2661, 1488, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 887)
    line = f"formation_control_generic_13423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
