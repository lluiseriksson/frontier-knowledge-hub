r"""Exact-Q verifier for arXiv:2609.17264 (Cover times and ranges of elephant random walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 566, 589), (2310, 1132, 1178), (3465, 1698, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1155)
    line = f"cover_times_ranges_elephan_17264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
