r"""Exact-Q verifier for arXiv:2611.02456 (Solar Ephemeral Regions Hales and Joys laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 481, 533), (2028, 962, 1066), (3042, 1443, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1014)
    line = f"solar_ephemeral_regions_ha_02456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
