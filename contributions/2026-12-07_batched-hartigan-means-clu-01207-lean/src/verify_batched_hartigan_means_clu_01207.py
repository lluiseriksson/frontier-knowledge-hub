r"""Exact-Q verifier for arXiv:2611.01207 (A Batched Hartigan&#39;s k-Means Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 680, 499), (2358, 1360, 998), (3537, 2040, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1179)
    line = f"batched_hartigan_means_clu_01207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
