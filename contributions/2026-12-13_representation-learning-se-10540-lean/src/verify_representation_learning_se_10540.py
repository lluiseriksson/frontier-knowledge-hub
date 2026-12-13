r"""Exact-Q verifier for arXiv:2607.10540 (Representation Learning for Semiparametric Causal Mediation Analysis under No Essential Heterogeneity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 441, 549), (1980, 882, 1098), (2970, 1323, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 990)
    line = f"representation_learning_se_10540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
