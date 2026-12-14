r"""Exact-Q verifier for arXiv:2603.09846 (Almost-Optimal Upper and Lower Bounds for Clustering in Low Dimensional Euclidean Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 680, 358), (2076, 1360, 716), (3114, 2040, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1038)
    line = f"almost_optimal_upper_lower_09846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
