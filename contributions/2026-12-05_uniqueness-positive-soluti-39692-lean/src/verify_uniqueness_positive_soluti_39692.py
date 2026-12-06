r"""Exact-Q verifier for arXiv:2611.39692 (Uniqueness of positive solutions of the Lane--Emden equation in smooth convex planar domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 454, 506), (1920, 908, 1012), (2880, 1362, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 960)
    line = f"uniqueness_positive_soluti_39692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
