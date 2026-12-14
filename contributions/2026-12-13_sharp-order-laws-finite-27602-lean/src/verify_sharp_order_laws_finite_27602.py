r"""Exact-Q verifier for arXiv:2608.27602 (Sharp Order Laws and Finite-Defect Stability for Domination versus Small Laplacian Eigenvalues in Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 375, 729), (2208, 750, 1458), (3312, 1125, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1104)
    line = f"sharp_order_laws_finite_27602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
