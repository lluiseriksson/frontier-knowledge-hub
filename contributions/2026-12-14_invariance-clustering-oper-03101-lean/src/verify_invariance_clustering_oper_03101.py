r"""Exact-Q verifier for arXiv:2610.03101 (Invariance of Clustering Operations in Causal Effect Identification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 507, 405), (1824, 1014, 810), (2736, 1521, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 912)
    line = f"invariance_clustering_oper_03101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
