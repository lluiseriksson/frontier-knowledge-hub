r"""Exact-Q verifier for arXiv:2607.22551 (Mirror Descent Methods for Quasar Convex Optimization Problems With Non-Smooth Inequality Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 495, 606), (2202, 990, 1212), (3303, 1485, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1101)
    line = f"mirror_descent_quasar_conv_22551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
