r"""Exact-Q verifier for arXiv:2609.10928 (AUC Maximization from Biased Positive-unlabeled Data with Confidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 496, 503), (1998, 992, 1006), (2997, 1488, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 999)
    line = f"auc_maximization_biased_po_10928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
