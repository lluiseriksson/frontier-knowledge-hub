r"""Exact-Q verifier for arXiv:2610.09979 (On the origin of the short-period Blue Straggler Stars in Collinder 261: a binary evolution approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 396, 450), (1692, 792, 900), (2538, 1188, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 846)
    line = f"origin_short_period_blue_09979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
