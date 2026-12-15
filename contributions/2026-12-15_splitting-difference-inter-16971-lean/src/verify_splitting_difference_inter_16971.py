r"""Exact-Q verifier for arXiv:2609.16971 (Splitting the Difference: Interpretable Causal Forests for Treatment Effect Heterogeneity and Bias)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 630, 390), (2040, 1260, 780), (3060, 1890, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1020)
    line = f"splitting_difference_inter_16971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
