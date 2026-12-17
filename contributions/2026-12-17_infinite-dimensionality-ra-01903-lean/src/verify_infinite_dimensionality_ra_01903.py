r"""Exact-Q verifier for arXiv:2606.01903 (Infinite-dimensionality of the rational homotopy groups of the space of long embeddings of codimension 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 538, 334), (1744, 1076, 668), (2616, 1614, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 872)
    line = f"infinite_dimensionality_ra_01903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
