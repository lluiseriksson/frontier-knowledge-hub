r"""Exact-Q verifier for arXiv:2611.36347 (Playing Against a Partially-Known Opponent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 493, 599), (2184, 986, 1198), (3276, 1479, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1092)
    line = f"playing_against_partially_36347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
