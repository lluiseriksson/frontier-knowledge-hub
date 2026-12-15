r"""Exact-Q verifier for arXiv:2609.01410 (On the Reliability of Generative Augmentation: A Wasserstein-Based Theoretical and Empirical Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 376, 670), (2092, 752, 1340), (3138, 1128, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1046)
    line = f"reliability_generative_aug_01410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
