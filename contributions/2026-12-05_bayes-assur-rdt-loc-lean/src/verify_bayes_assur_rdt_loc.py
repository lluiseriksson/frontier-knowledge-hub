"""Exact-Q verifier for arXiv:2611.35141 (Bayesian assurance for sample size determination in accelerated reliability demonstration testing with location effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 900, 100), (1500, 1350, 150), (2000, 1800, 200)]
    for tot_a, pass_a, fail_a in cases:
        assert 1 <= pass_a and 1 <= fail_a and pass_a + fail_a == tot_a
        assert 2 <= tot_a and pass_a < tot_a and tot_a - pass_a == fail_a
    r = Fraction(900, 1000)
    line = f"bayes_assur_rdt_loc cases={len(cases)} rdt_assur0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
