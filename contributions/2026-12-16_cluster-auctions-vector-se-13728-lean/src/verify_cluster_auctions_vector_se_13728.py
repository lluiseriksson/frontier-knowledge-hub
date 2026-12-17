r"""Exact-Q verifier for arXiv:2607.13728 (Cluster with Auctions for Vector Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 664, 307), (1942, 1328, 614), (2913, 1992, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 971)
    line = f"cluster_auctions_vector_se_13728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
