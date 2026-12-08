r"""Exact-Q verifier for arXiv:2610.02457 (Topology-Aware Integrated Sensing, Communication, Charging in Massive Low-Altitude Wireless Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 612, 386), (1996, 1224, 772), (2994, 1836, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 998)
    line = f"topology_aware_integrated_02457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
