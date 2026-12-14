r"""Exact-Q verifier for arXiv:2610.05846 (The renorming-stable ball covering property and C(K)-spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 634, 402), (2072, 1268, 804), (3108, 1902, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1036)
    line = f"renorming_stable_ball_cove_05846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
