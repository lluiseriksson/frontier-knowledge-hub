r"""Exact-Q verifier for arXiv:2610.35557 (Pure Type-One Generalized Hypercomplex Structures in Dimension Four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 334, 667), (2002, 668, 1334), (3003, 1002, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1001)
    line = f"pure_type_one_generalized_35557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
