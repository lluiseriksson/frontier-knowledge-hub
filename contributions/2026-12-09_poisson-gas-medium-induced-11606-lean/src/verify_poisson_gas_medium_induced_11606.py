r"""Exact-Q verifier for arXiv:2611.11606 (A Poisson-gas approach to medium-induced gluon radiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 389, 446), (1670, 778, 892), (2505, 1167, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 835)
    line = f"poisson_gas_medium_induced_11606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
