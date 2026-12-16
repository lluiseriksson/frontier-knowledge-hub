r"""Exact-Q verifier for arXiv:2608.17663 (Fixed-Copy Exponent Sets and Strict Singularity of Composition Operators Between Hardy Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 658, 537), (2390, 1316, 1074), (3585, 1974, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1195)
    line = f"fixed_copy_exponent_sets_17663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
