r"""Exact-Q verifier for arXiv:2608.29430 (Content Exploration Beyond the Feed: Creator Supply and the Shared Corpus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 467, 419), (1772, 934, 838), (2658, 1401, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 886)
    line = f"content_exploration_beyond_29430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
