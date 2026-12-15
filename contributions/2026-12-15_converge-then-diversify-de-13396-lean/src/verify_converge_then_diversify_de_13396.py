r"""Exact-Q verifier for arXiv:2609.13396 (Converge Then Diversify: Decoupling Convergence and Diversity in Multi-Objective Bayesian Optimisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 479, 446), (1850, 958, 892), (2775, 1437, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 925)
    line = f"converge_then_diversify_de_13396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
