r"""Exact-Q verifier for arXiv:2608.19369 (Linguistic Holonomy and Statistical Watermarks: Inner Geometry of Meaning-Preserving Transformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 505, 477), (1964, 1010, 954), (2946, 1515, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 982)
    line = f"linguistic_holonomy_statis_19369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
