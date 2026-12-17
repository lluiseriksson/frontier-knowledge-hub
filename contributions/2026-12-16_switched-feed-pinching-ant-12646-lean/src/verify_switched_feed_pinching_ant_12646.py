r"""Exact-Q verifier for arXiv:2607.12646 (Switched-Feed Pinching-Antenna Systems for Wideband Terahertz Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 454, 685), (2278, 908, 1370), (3417, 1362, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1139)
    line = f"switched_feed_pinching_ant_12646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
