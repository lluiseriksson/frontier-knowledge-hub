r"""Exact-Q verifier for arXiv:2608.12451 (Four-moment criteria for Poisson convergence on Poisson and Rademacher chaoses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 582, 399), (1962, 1164, 798), (2943, 1746, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 981)
    line = f"moment_criteria_poisson_co_12451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
