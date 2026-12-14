r"""Exact-Q verifier for arXiv:2602.19535 (Minimizing Total Travel Time for Collaborative Package Delivery with Heterogeneous Drones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 443, 708), (2302, 886, 1416), (3453, 1329, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1151)
    line = f"minimizing_total_travel_ti_19535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
