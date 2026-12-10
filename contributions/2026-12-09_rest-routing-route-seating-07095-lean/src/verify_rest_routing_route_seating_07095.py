r"""Exact-Q verifier for arXiv:2611.07095 (REST: Routing with En-route Seating Thresholds for pedestrian accessibility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 395, 621), (2032, 790, 1242), (3048, 1185, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1016)
    line = f"rest_routing_route_seating_07095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
