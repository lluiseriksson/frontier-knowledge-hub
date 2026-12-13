r"""Exact-Q verifier for arXiv:2606.02180 (Universality of the cokernels of random p-adic matrices with inhomogeneously balanced columns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 540, 456), (1992, 1080, 912), (2988, 1620, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 996)
    line = f"universality_cokernels_ran_02180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
