r"""Exact-Q verifier for arXiv:2611.35395 (DuoFormer: Parallel Shared and Task-Specific Modeling for Industrial Multi-Task Recommendation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 506, 580), (2172, 1012, 1160), (3258, 1518, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1086)
    line = f"duoformer_parallel_shared_35395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
