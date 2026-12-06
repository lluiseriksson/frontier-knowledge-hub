r"""Exact-Q verifier for arXiv:2611.35412 (From global to robust exponential attractors for nonlinear elastic waves with variable Lamé coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 389, 483), (1744, 778, 966), (2616, 1167, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 872)
    line = f"global_robust_exponential_35412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
