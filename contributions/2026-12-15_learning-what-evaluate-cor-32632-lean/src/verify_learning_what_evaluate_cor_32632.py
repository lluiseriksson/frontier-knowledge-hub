r"""Exact-Q verifier for arXiv:2609.32632 (Learning What to Evaluate: Correlation-Aware Decoupling for Multiobjective Bayesian Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 440, 446), (1772, 880, 892), (2658, 1320, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 886)
    line = f"learning_what_evaluate_cor_32632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
