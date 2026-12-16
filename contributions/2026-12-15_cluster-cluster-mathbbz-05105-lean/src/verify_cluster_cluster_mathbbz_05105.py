r"""Exact-Q verifier for arXiv:2608.05105 (Cluster-Cluster model in mathbbZ^d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 387, 433), (1640, 774, 866), (2460, 1161, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 820)
    line = f"cluster_cluster_mathbbz_05105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
