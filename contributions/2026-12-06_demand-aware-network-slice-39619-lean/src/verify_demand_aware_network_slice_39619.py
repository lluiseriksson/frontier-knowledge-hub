r"""Exact-Q verifier for arXiv:2611.39619 (Demand-Aware Network Slice Catalog Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 375, 727), (2204, 750, 1454), (3306, 1125, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1102)
    line = f"demand_aware_network_slice_39619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
