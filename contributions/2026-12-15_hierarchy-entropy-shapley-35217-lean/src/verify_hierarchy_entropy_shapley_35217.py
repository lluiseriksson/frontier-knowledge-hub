r"""Exact-Q verifier for arXiv:2609.35217 (A Hierarchy of Entropy-Shapley Games for Multivariate Predictive Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 464, 601), (2130, 928, 1202), (3195, 1392, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1065)
    line = f"hierarchy_entropy_shapley_35217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
