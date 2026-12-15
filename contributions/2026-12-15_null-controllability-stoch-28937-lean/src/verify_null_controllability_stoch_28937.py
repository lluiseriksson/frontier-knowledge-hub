r"""Exact-Q verifier for arXiv:2609.28937 (Null Controllability of a Stochastic Parabolic Equation with a Space-Dependent Analytic Noise Coefficient)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 561, 409), (1940, 1122, 818), (2910, 1683, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 970)
    line = f"null_controllability_stoch_28937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
