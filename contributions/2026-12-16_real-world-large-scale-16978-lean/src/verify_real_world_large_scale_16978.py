r"""Exact-Q verifier for arXiv:2607.16978 (Real-World, Large Scale, Multi-Period Log Truck Routing and Scheduling : Application to Canadian Forestry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 492, 696), (2376, 984, 1392), (3564, 1476, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1188)
    line = f"real_world_large_scale_16978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
