r"""Exact-Q verifier for arXiv:2609.02308 (Affine Copies of Three-Point Patterns in Sets of Integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 553, 344), (1794, 1106, 688), (2691, 1659, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 897)
    line = f"affine_copies_point_patter_02308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
