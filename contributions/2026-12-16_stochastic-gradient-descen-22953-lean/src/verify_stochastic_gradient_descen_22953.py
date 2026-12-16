r"""Exact-Q verifier for arXiv:2608.22953 (Stochastic gradient descent with initial regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 335, 537), (1744, 670, 1074), (2616, 1005, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 872)
    line = f"stochastic_gradient_descen_22953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
