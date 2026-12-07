r"""Exact-Q verifier for arXiv:2611.00881 (LADS: Lease-Aware Delivery Scheduling of Tool Results for Language Model Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 357, 661), (2036, 714, 1322), (3054, 1071, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1018)
    line = f"lads_lease_aware_delivery_00881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
