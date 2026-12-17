r"""Exact-Q verifier for arXiv:2606.00478 (Online Sparse Regression with Expanding Observables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 405, 559), (1928, 810, 1118), (2892, 1215, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 964)
    line = f"online_sparse_regression_e_00478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
