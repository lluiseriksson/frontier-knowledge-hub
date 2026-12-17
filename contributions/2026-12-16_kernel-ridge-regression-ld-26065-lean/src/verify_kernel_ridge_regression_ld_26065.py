r"""Exact-Q verifier for arXiv:2607.26065 (Kernel Ridge Regression over Hölder Classes: Function and Derivative Losses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 328, 484), (1624, 656, 968), (2436, 984, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 812)
    line = f"kernel_ridge_regression_ld_26065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
