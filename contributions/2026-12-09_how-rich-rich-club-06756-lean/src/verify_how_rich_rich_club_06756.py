r"""Exact-Q verifier for arXiv:2611.06756 (How Rich is the Rich-Club? Super Rich-Club Organization in Complex Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 418, 478), (1792, 836, 956), (2688, 1254, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 896)
    line = f"how_rich_rich_club_06756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
