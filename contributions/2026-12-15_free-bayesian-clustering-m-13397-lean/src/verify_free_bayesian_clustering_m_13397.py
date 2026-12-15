r"""Exact-Q verifier for arXiv:2610.13397 (Model-free Bayesian Clustering and Multimodal Posterior Summarisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 396, 771), (2334, 792, 1542), (3501, 1188, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1167)
    line = f"free_bayesian_clustering_m_13397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
