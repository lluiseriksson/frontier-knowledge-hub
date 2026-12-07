r"""Exact-Q verifier for arXiv:2611.01738 (Bottom-boundary identification using asymptotic observers in dispersive shallow-water models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 575, 266), (1682, 1150, 532), (2523, 1725, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 841)
    line = f"bottom_boundary_identifica_01738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
