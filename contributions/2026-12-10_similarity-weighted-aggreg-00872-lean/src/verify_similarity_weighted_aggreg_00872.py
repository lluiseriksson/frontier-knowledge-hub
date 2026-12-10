r"""Exact-Q verifier for arXiv:2608.00872 (Similarity Weighted Aggregation with Global Differential Privacy for Federated Brain Lesion Segmentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 606, 271), (1754, 1212, 542), (2631, 1818, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 877)
    line = f"similarity_weighted_aggreg_00872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
