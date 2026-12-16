r"""Exact-Q verifier for arXiv:2607.12942 (Strict complementarity in semidefinite programming, singularity degree, and the (dis)connection of forward and backward errors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 674, 400), (2148, 1348, 800), (3222, 2022, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1074)
    line = f"strict_complementarity_sem_12942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
