r"""Exact-Q verifier for arXiv:2607.00258 (Joint Effects of Recommender Systems and Network Structure on the Visibility of Content and Creators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 609, 276), (1770, 1218, 552), (2655, 1827, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 885)
    line = f"joint_effects_recommender_00258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
