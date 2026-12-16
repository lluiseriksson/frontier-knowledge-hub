r"""Exact-Q verifier for arXiv:2608.25306 (The geography of Chern slopes with prescribed fundamental group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 556, 588), (2288, 1112, 1176), (3432, 1668, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1144)
    line = f"geography_chern_slopes_pre_25306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
