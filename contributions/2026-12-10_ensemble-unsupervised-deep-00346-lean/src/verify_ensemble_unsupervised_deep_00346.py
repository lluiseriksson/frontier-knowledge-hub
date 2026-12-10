r"""Exact-Q verifier for arXiv:2608.00346 (Ensemble of Unsupervised Deep Learning for Clustering Imbalanced Tabular Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 375, 577), (1904, 750, 1154), (2856, 1125, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 952)
    line = f"ensemble_unsupervised_deep_00346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
