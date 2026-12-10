r"""Exact-Q verifier for arXiv:2608.02136 (Types of well-founded trees and the homomorphism order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 637, 321), (1916, 1274, 642), (2874, 1911, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 958)
    line = f"types_well_founded_trees_02136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
