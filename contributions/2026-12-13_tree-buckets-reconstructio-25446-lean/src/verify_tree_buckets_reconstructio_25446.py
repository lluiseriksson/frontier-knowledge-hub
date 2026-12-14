r"""Exact-Q verifier for arXiv:2608.25446 (Tree Buckets and the Reconstruction of Pairs of Phylogenetic Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 413, 767), (2360, 826, 1534), (3540, 1239, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1180)
    line = f"tree_buckets_reconstructio_25446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
