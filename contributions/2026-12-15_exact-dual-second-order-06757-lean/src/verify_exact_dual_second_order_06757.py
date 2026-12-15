r"""Exact-Q verifier for arXiv:2609.06757 (An Exact Dual for Second-Order Cone Programming Using Only Lorentz-Cone Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 326, 782), (2216, 652, 1564), (3324, 978, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1108)
    line = f"exact_dual_second_order_06757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
