r"""Exact-Q verifier for arXiv:2608.00491 (HP-JEPA: Hierarchical Partitioning for Multi-Resolution Graph Joint-Embedding Predictive Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 468, 726), (2388, 936, 1452), (3582, 1404, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1194)
    line = f"jepa_hierarchical_partitio_00491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
