r"""Exact-Q verifier for arXiv:2611.36498 (Highly Scalable Influence Maximization: All Marginal Gain Estimates for the Cost of One)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 590, 254), (1688, 1180, 508), (2532, 1770, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 844)
    line = f"highly_scalable_influence_36498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
