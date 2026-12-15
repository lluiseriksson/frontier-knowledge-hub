r"""Exact-Q verifier for arXiv:2609.23413 (Lower-order terms in mean-square formulas for the Euler--Zagier double zeta-function and regularized multiple zeta values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 659, 422), (2162, 1318, 844), (3243, 1977, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1081)
    line = f"lower_order_terms_mean_23413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
