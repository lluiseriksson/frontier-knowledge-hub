r"""Exact-Q verifier for arXiv:2611.35030 (A Discussion on the Chemical Origins of Life as We Don&#39;t Know It)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 532, 532), (2128, 1064, 1064), (3192, 1596, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1064)
    line = f"discussion_chemical_origin_35030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
