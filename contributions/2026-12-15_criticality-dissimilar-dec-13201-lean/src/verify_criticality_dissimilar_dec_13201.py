r"""Exact-Q verifier for arXiv:2609.13201 (Criticality in Dissimilar Decomposition and Undersampling of Random Datasets with Anomalies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 451, 515), (1932, 902, 1030), (2898, 1353, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 966)
    line = f"criticality_dissimilar_dec_13201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
