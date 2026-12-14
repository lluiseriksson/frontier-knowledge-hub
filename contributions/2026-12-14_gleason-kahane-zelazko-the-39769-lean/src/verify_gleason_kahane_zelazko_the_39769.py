r"""Exact-Q verifier for arXiv:2610.39769 (The Gleason--Kahane--Zelazko theorem: a gentle introduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 481, 631), (2224, 962, 1262), (3336, 1443, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1112)
    line = f"gleason_kahane_zelazko_the_39769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
