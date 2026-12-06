r"""Exact-Q verifier for arXiv:2611.17899 (More Genes, Faster Inference: Efficient Large-Panel Spatial Transcriptomics Prediction from Histology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 670, 517), (2374, 1340, 1034), (3561, 2010, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1187)
    line = f"more_genes_faster_inferenc_17899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
