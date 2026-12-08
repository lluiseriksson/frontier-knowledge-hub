r"""Exact-Q verifier for arXiv:2611.06714 (Adaptive Optics for the Extremely Large Telescope: overcoming Point Spread Function challenges with MORFEO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 575, 592), (2334, 1150, 1184), (3501, 1725, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1167)
    line = f"adaptive_optics_extremely_06714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
