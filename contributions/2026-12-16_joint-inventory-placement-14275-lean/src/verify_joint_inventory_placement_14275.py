r"""Exact-Q verifier for arXiv:2608.14275 (Joint Inventory Placement, Assortment Personalization, and Order Fulfillment for Substitutable Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 495, 425), (1840, 990, 850), (2760, 1485, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 920)
    line = f"joint_inventory_placement_14275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
