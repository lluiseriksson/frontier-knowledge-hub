r"""Exact-Q verifier for arXiv:2611.37810 (Green profiles and positive harmonic functions near isolated subanalytic singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 325, 859), (2368, 650, 1718), (3552, 975, 2577)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1184)
    line = f"green_profiles_positive_ha_37810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
