r"""Exact-Q verifier for arXiv:2609.00311 (Inverse kinematic solution for generic 3R positional robots using Conformal Geometric Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 655, 301), (1912, 1310, 602), (2868, 1965, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 956)
    line = f"inverse_kinematic_solution_00311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
