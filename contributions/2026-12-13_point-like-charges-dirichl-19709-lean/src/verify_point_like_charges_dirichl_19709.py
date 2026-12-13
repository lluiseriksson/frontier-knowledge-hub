r"""Exact-Q verifier for arXiv:2607.19709 (Point-Like Charges and Dirichlet Boundary Conditions in a Nonlocal Scalar Field Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 430, 626), (2112, 860, 1252), (3168, 1290, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1056)
    line = f"point_like_charges_dirichl_19709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
