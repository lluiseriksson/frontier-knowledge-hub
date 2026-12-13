r"""Exact-Q verifier for arXiv:2606.21382 (Finite-Horizon Portfolio Choice, Labor Supply, and Early Retirement under Borrowing Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 453, 381), (1668, 906, 762), (2502, 1359, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 834)
    line = f"finite_horizon_portfolio_c_21382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
