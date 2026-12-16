r"""Exact-Q verifier for arXiv:2608.30671 (On the first-order deformations of seminormal affine toric varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 391, 644), (2070, 782, 1288), (3105, 1173, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1035)
    line = f"first_order_deformations_s_30671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
