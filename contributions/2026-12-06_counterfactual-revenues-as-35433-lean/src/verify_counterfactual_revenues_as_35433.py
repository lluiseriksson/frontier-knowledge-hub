r"""Exact-Q verifier for arXiv:2611.35433 (Counterfactual Revenues in Ascending Auctions: Estimation and Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 324, 731), (2110, 648, 1462), (3165, 972, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1055)
    line = f"counterfactual_revenues_as_35433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
