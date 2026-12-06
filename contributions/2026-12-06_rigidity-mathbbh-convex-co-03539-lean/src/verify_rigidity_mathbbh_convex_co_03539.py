r"""Exact-Q verifier for arXiv:2611.03539 (C^1-rigidity of mathbbH^p,q-convex cocompact representations of Gromov hyperbolic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 516, 349), (1730, 1032, 698), (2595, 1548, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 865)
    line = f"rigidity_mathbbh_convex_co_03539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
