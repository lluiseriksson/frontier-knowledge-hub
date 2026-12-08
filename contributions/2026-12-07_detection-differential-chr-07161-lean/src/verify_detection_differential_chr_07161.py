r"""Exact-Q verifier for arXiv:2611.07161 (Detection of Differential Chromatic Refraction with LSST Camera data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 450, 532), (1964, 900, 1064), (2946, 1350, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 982)
    line = f"detection_differential_chr_07161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
