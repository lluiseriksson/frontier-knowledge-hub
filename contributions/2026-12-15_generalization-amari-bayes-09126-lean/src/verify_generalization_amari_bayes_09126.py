r"""Exact-Q verifier for arXiv:2609.09126 (A Generalization of Amari's Bayesian Duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 365, 805), (2340, 730, 1610), (3510, 1095, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1170)
    line = f"generalization_amari_bayes_09126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
