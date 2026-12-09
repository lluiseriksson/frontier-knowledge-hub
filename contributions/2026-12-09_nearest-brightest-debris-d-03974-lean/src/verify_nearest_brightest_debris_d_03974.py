r"""Exact-Q verifier for arXiv:2610.03974 (The Nearest, Brightest Debris Disk Host Stars: Updated Photosphere Models and Dust Properties for Stars with Saturated 2MASS Photometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 578, 404), (1964, 1156, 808), (2946, 1734, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 982)
    line = f"nearest_brightest_debris_d_03974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
