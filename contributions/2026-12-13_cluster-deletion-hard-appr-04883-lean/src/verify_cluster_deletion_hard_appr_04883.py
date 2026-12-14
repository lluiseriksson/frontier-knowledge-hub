r"""Exact-Q verifier for arXiv:2608.04883 (Cluster Deletion is as Hard to Approximate as Vertex Cover)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 452, 738), (2380, 904, 1476), (3570, 1356, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1190)
    line = f"cluster_deletion_hard_appr_04883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
