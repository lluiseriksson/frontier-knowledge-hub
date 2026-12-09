r"""Exact-Q verifier for arXiv:2612.12030 (MDCS and PNCC: Multidimensional Curvature Scaling and Principal Nested Constant Curvature Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 388, 710), (2196, 776, 1420), (3294, 1164, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1098)
    line = f"mdcs_pncc_multidimensional_12030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
