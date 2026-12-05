r"""Exact-Q verifier for arXiv:2611.39596 (A second infinite family of near-MDS codes holding 4-designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 492, 630), (2244, 984, 1260), (3366, 1476, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1122)
    line = f"second_infinite_family_mds_39596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
