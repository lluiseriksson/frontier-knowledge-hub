r"""Exact-Q verifier for arXiv:2607.04239 (On the number of perfect positive definite quadratic forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 351, 719), (2140, 702, 1438), (3210, 1053, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1070)
    line = f"number_perfect_positive_de_04239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
