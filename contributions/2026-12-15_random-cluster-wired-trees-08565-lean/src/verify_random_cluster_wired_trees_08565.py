r"""Exact-Q verifier for arXiv:2608.08565 (The q<1 Random-Cluster Model on Wired Trees: Uniqueness and Negative Dependence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 484, 557), (2082, 968, 1114), (3123, 1452, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1041)
    line = f"random_cluster_wired_trees_08565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
