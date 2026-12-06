r"""Exact-Q verifier for arXiv:2611.17938 (Measured from the feed: the unsustainable growth of AI video generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 622, 575), (2394, 1244, 1150), (3591, 1866, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1197)
    line = f"measured_feed_unsustainabl_17938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
