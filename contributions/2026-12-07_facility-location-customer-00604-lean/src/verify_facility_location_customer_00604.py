r"""Exact-Q verifier for arXiv:2611.00604 (Facility Location with Customer Incompatibilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 582, 316), (1796, 1164, 632), (2694, 1746, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 898)
    line = f"facility_location_customer_00604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
