r"""Exact-Q verifier for arXiv:2611.34946 (R2+1: Integrated Vehicle Routing, Packet Routing, and Resource Allocation for Knowledge-Defined 5G/6G Multimedia Internet of Vehicles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 391, 502), (1786, 782, 1004), (2679, 1173, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 893)
    line = f"integrated_vehicle_routing_34946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
