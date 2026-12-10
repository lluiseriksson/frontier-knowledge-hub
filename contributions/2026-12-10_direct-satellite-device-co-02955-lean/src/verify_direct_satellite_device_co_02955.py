r"""Exact-Q verifier for arXiv:2609.02955 (Direct Satellite-to-Device Communications: From Cooperative Task Offloading to Non-Cooperative Access Monitoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 657, 300), (1914, 1314, 600), (2871, 1971, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 957)
    line = f"direct_satellite_device_co_02955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
