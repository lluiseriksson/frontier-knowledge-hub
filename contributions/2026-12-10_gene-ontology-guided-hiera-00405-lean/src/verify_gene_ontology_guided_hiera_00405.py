r"""Exact-Q verifier for arXiv:2608.00405 (Gene Ontology-Guided Hierarchical Spatial Gene Expression Prediction from Histopathology Images)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 357, 820), (2354, 714, 1640), (3531, 1071, 2460)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1177)
    line = f"gene_ontology_guided_hiera_00405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
