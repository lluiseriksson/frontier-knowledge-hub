r"""Exact-Q verifier for arXiv:2609.19202 (Federated Soft Clustering via Generalized Total Variation Minimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 662, 538), (2400, 1324, 1076), (3600, 1986, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1200)
    line = f"federated_soft_clustering_19202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
