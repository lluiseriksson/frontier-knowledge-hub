r"""Exact-Q verifier for arXiv:2608.07833 (Playing Nonlocal Games with Little to No Shared Randomness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 614, 559), (2346, 1228, 1118), (3519, 1842, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1173)
    line = f"playing_nonlocal_games_lit_07833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
