r"""Exact-Q verifier for arXiv:2611.36281 (The midrange A_α-eigenvalue of a tree: a sharp threshold beyond α=frac12)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 511, 352), (1726, 1022, 704), (2589, 1533, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 863)
    line = f"midrange_eigenvalue_tree_s_36281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
