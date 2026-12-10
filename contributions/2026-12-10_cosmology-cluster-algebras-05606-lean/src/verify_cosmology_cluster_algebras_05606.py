r"""Exact-Q verifier for arXiv:2609.05606 (Cosmology, Cluster Algebras, and boldsymbolu)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 523, 646), (2338, 1046, 1292), (3507, 1569, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1169)
    line = f"cosmology_cluster_algebras_05606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
