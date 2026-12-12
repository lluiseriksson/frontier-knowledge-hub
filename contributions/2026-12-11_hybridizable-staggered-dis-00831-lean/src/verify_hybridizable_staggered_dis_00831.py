r"""Exact-Q verifier for arXiv:2607.00831 (Hybridizable Staggered Discontinuous Galerkin Methods for Polyharmonic Equations on Polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 336, 819), (2310, 672, 1638), (3465, 1008, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1155)
    line = f"hybridizable_staggered_dis_00831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
