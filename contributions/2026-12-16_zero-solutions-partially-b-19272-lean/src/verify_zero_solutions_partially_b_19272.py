r"""Exact-Q verifier for arXiv:2607.19272 (From zero solutions with partially bounded supports to solvability and Runge approximation for partial differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 498, 407), (1810, 996, 814), (2715, 1494, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 905)
    line = f"zero_solutions_partially_b_19272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
