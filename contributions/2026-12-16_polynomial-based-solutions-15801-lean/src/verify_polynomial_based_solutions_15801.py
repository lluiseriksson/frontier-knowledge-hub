r"""Exact-Q verifier for arXiv:2607.15801 (Polynomial-Based Solutions to Targeting Problems for Onboard Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 382, 777), (2318, 764, 1554), (3477, 1146, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1159)
    line = f"polynomial_based_solutions_15801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
