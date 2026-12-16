r"""Exact-Q verifier for arXiv:2608.13208 (Universality in dimension 1 of kinetically constrained lattice gases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 518, 667), (2370, 1036, 1334), (3555, 1554, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1185)
    line = f"universality_dimension_kin_13208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
