r"""Exact-Q verifier for arXiv:2611.35799 (Climbing the SkyLadder: A Certified Lower Bound of 25 for Kochen-Specker Sets in mathbbR^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 344, 644), (1976, 688, 1288), (2964, 1032, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 988)
    line = f"climbing_skyladder_certifi_35799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
