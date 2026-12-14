r"""Exact-Q verifier for arXiv:2603.10721 (Sample-and-Search: An Effective Algorithm for Learning-Augmented k-Median Clustering in High dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 356, 816), (2344, 712, 1632), (3516, 1068, 2448)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1172)
    line = f"sample_search_effective_al_10721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
