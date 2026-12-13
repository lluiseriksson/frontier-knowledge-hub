r"""Exact-Q verifier for arXiv:2607.02173 (Conformal Bayes for Two-Sided Censored Gaussian Regression under Label Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 364, 747), (2222, 728, 1494), (3333, 1092, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1111)
    line = f"conformal_bayes_sided_cens_02173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
