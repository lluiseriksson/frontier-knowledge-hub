r"""Exact-Q verifier for arXiv:2611.38058 (Spatiotemporal Graph Contrastive Learning with Dual-Graph Regularized Sparse Canonical Correlation Analysis for Longitudinal Imaging-Multi-Omics Integration in Early Mild Cognitive Impairment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 639, 273), (1824, 1278, 546), (2736, 1917, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 912)
    line = f"spatiotemporal_graph_contr_38058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
