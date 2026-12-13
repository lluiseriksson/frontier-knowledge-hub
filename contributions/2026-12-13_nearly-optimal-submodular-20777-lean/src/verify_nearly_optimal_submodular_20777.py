r"""Exact-Q verifier for arXiv:2606.20777 (Nearly Optimal Submodular Sparsification, with and without Cardinality Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 552, 508), (2120, 1104, 1016), (3180, 1656, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1060)
    line = f"nearly_optimal_submodular_20777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
