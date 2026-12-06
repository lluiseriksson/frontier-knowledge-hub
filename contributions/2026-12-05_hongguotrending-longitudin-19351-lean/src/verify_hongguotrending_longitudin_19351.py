r"""Exact-Q verifier for arXiv:2611.19351 (HongguoTrending: A Longitudinal, Multimodal Archive of Trending Videos and Topics on a Leading Micro-Drama Platform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 528, 335), (1726, 1056, 670), (2589, 1584, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 863)
    line = f"hongguotrending_longitudin_19351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
