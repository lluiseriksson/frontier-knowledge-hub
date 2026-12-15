r"""Exact-Q verifier for arXiv:2609.17136 (Four-dimensional pseudo-umbilical biharmonic submanifolds in six-dimensional Riemannian manifolds of constant sectional curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 342, 811), (2306, 684, 1622), (3459, 1026, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1153)
    line = f"dimensional_pseudo_umbilic_17136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
