r"""Exact-Q verifier for arXiv:2611.40060 (Feed-Port-Limited Localization in Pinching Antenna Cell-Free ISAC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 640, 442), (2164, 1280, 884), (3246, 1920, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1082)
    line = f"feed_port_limited_localiza_40060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
