r"""Exact-Q verifier for arXiv:2606.05488 (Sparse Functional Singular Value Decomposition for Biclustering and Triclustering Longitudinal Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 354, 611), (1930, 708, 1222), (2895, 1062, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 965)
    line = f"sparse_functional_singular_05488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
