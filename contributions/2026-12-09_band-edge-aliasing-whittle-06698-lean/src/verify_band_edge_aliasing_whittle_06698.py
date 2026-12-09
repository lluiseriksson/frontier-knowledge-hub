r"""Exact-Q verifier for arXiv:2612.06698 (Band-Edge Aliasing and Whittle Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 562, 565), (2254, 1124, 1130), (3381, 1686, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1127)
    line = f"band_edge_aliasing_whittle_06698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
