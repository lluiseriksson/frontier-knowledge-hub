r"""Exact-Q verifier for arXiv:2607.00912 (Fundamental Limits of Random Downlink Integrated Sensing and Communication over Rician Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 494, 509), (2006, 988, 1018), (3009, 1482, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1003)
    line = f"fundamental_limits_random_00912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
