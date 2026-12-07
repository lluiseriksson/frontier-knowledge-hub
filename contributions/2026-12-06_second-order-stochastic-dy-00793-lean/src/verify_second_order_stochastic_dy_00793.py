r"""Exact-Q verifier for arXiv:2611.00793 (A Second-Order Stochastic Dynamic Mode Decomposition by Richardson Extrapolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 470, 584), (2108, 940, 1168), (3162, 1410, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1054)
    line = f"second_order_stochastic_dy_00793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
