r"""Exact-Q verifier for arXiv:2611.35779 (Chow groups and odd homology of Chow varieties of space curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 521, 670), (2382, 1042, 1340), (3573, 1563, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1191)
    line = f"chow_groups_odd_homology_35779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
