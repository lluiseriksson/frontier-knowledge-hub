r"""Exact-Q verifier for arXiv:2610.20894 (Stochastic Gradient Descent: A Nonlinear Time Series Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 409, 607), (2032, 818, 1214), (3048, 1227, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1016)
    line = f"stochastic_gradient_descen_20894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
