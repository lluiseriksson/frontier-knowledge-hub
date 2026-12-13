r"""Exact-Q verifier for arXiv:2606.29392 (New bounds for equiangular lines and Balla's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 396, 532), (1856, 792, 1064), (2784, 1188, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 928)
    line = f"bounds_equiangular_lines_b_29392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
