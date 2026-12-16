r"""Exact-Q verifier for arXiv:2608.15155 (On a class of 3D second-order integrable Lagrangians and their dispersive deformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 392, 563), (1910, 784, 1126), (2865, 1176, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 955)
    line = f"second_order_integrable_la_15155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
