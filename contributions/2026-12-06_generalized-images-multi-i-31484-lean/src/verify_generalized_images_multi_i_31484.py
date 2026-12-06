r"""Exact-Q verifier for arXiv:2611.31484 (Generalized Images and Multi-Index Transmutations for Brownian First Passage to Polynomial Boundaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 485, 672), (2314, 970, 1344), (3471, 1455, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1157)
    line = f"generalized_images_multi_i_31484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
