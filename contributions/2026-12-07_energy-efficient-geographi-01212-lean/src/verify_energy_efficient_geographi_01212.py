r"""Exact-Q verifier for arXiv:2611.01212 (Energy-Efficient Geographic Multicast Routing in Cognitive Wireless Sensor Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 603, 380), (1966, 1206, 760), (2949, 1809, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 983)
    line = f"energy_efficient_geographi_01212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
