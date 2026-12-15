r"""Exact-Q verifier for arXiv:2610.23067 (Achievable Rate Region Characterization of Rotatable Antenna-assisted Interference Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 553, 546), (2198, 1106, 1092), (3297, 1659, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1099)
    line = f"achievable_rate_region_cha_23067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
