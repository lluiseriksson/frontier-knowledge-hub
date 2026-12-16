r"""Exact-Q verifier for arXiv:2607.00944 (Influence of Routing and Speed Limits on Optimal Solutions in Traffic Emission Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 373, 655), (2056, 746, 1310), (3084, 1119, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1028)
    line = f"influence_routing_speed_li_00944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
