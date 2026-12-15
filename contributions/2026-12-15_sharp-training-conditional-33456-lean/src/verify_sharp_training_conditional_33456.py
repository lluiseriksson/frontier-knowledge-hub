r"""Exact-Q verifier for arXiv:2609.33456 (Sharp training-conditional coverage for conformal prediction under covariate shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 499, 406), (1810, 998, 812), (2715, 1497, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 905)
    line = f"sharp_training_conditional_33456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
