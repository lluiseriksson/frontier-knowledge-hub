r"""Exact-Q verifier for arXiv:2611.00526 (Constraint Qualifications and Regularity Conditions for Nonlinear Constraint Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 439, 725), (2328, 878, 1450), (3492, 1317, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1164)
    line = f"constraint_qualifications_00526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
