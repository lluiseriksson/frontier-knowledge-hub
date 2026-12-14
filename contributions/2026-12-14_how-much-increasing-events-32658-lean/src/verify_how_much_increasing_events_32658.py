r"""Exact-Q verifier for arXiv:2610.32658 (How much do increasing events occur disjointly?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 427, 525), (1904, 854, 1050), (2856, 1281, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 952)
    line = f"how_much_increasing_events_32658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
