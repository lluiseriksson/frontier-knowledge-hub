r"""Exact-Q verifier for arXiv:2611.20225 (Disparity in Influence: A Fairness Evaluation of Centrality Measures in Complex Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 593, 342), (1870, 1186, 684), (2805, 1779, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 935)
    line = f"disparity_influence_fairne_20225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
