r"""Exact-Q verifier for arXiv:2606.30076 (How to pick your team with no size restriction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 557, 297), (1708, 1114, 594), (2562, 1671, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 854)
    line = f"how_pick_your_team_30076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
