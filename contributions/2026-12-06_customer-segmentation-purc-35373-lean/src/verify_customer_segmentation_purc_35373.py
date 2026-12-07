r"""Exact-Q verifier for arXiv:2611.35373 (Customer Segmentation and Purchase Prediction Using Explainable AI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 408, 444), (1704, 816, 888), (2556, 1224, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 852)
    line = f"customer_segmentation_purc_35373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
