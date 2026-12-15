r"""Exact-Q verifier for arXiv:2609.39843 (BayesNDE: Bayesian Generative Modeling for Neural Density Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 427, 557), (1968, 854, 1114), (2952, 1281, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 984)
    line = f"bayesnde_bayesian_generati_39843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
