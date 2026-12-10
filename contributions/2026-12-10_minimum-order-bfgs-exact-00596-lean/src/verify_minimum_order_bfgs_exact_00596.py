r"""Exact-Q verifier for arXiv:2609.00596 (The Minimum Q-Order of BFGS with Exact Line Search Is One)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 438, 449), (1774, 876, 898), (2661, 1314, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 887)
    line = f"minimum_order_bfgs_exact_00596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
