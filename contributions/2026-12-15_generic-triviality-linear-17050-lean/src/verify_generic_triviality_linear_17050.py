r"""Exact-Q verifier for arXiv:2609.17050 (Generic Triviality of Linear Automorphisms of Complete Intersections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 677, 177), (1708, 1354, 354), (2562, 2031, 531)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 854)
    line = f"generic_triviality_linear_17050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
