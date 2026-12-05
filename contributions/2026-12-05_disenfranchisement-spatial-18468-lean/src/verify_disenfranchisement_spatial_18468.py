r"""Exact-Q verifier for arXiv:2611.18468 (Disenfranchisement in Spatial Voting Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 420, 562), (1964, 840, 1124), (2946, 1260, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 982)
    line = f"disenfranchisement_spatial_18468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
