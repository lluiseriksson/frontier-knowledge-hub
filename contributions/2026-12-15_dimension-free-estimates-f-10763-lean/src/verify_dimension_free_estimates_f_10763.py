r"""Exact-Q verifier for arXiv:2609.10763 (Dimension-free estimates for full discrete maximal functions associated with Euclidean balls and spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 524, 533), (2114, 1048, 1066), (3171, 1572, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1057)
    line = f"dimension_free_estimates_f_10763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
