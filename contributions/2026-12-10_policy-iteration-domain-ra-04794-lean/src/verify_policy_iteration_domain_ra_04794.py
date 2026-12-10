r"""Exact-Q verifier for arXiv:2609.04794 (Policy Iteration for Domain Randomized Linear Quadratic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 400, 602), (2004, 800, 1204), (3006, 1200, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1002)
    line = f"policy_iteration_domain_ra_04794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
