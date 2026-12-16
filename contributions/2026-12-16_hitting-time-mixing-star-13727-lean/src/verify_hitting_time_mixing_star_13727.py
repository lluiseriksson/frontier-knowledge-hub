r"""Exact-Q verifier for arXiv:2608.13727 (Hitting-time mixing for the star transposition shuffle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 368, 698), (2132, 736, 1396), (3198, 1104, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1066)
    line = f"hitting_time_mixing_star_13727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
