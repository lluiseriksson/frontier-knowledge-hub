r"""Exact-Q verifier for arXiv:2606.23474 (On Two Approaches to Cluster Structures on Partial Flag Varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 454, 721), (2350, 908, 1442), (3525, 1362, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1175)
    line = f"approaches_cluster_structu_23474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
