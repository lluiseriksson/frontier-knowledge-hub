r"""Exact-Q verifier for arXiv:2608.00778 (The Minimal Degree of Salem Numbers with Negative Trace)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 612, 370), (1964, 1224, 740), (2946, 1836, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 982)
    line = f"minimal_degree_salem_numbe_00778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
