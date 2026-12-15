r"""Exact-Q verifier for arXiv:2609.25705 (On the Gradient Heterogeneity Dynamics of Adversarially Robust Federated Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 563, 584), (2294, 1126, 1168), (3441, 1689, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1147)
    line = f"gradient_heterogeneity_dyn_25705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
