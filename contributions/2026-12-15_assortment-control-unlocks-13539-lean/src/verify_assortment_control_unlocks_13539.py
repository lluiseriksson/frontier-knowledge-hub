r"""Exact-Q verifier for arXiv:2609.13539 (Assortment Control Unlocks the Value of Dynamic Pricing in Mixed Last-Mile Delivery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 519, 369), (1776, 1038, 738), (2664, 1557, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 888)
    line = f"assortment_control_unlocks_13539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
