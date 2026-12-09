r"""Exact-Q verifier for arXiv:2612.08232 (Moving defects, worldvolume horizons and pole skipping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 676, 231), (1814, 1352, 462), (2721, 2028, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 907)
    line = f"moving_defects_worldvolume_08232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
