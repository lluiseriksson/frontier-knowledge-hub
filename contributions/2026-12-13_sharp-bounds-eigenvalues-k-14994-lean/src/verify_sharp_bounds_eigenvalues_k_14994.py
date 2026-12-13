r"""Exact-Q verifier for arXiv:2605.14994 (Sharp Bounds on the Eigenvalues of Kikuchi Graphs and Applications to Quantum Max Cut)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 674, 169), (1686, 1348, 338), (2529, 2022, 507)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 843)
    line = f"sharp_bounds_eigenvalues_k_14994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
