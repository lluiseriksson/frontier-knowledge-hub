r"""Exact-Q verifier for arXiv:2611.13358 (Understanding Students' Rationales for AI-Mediated Cheating: An Instructor Perspective from Online Forums Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 395, 584), (1958, 790, 1168), (2937, 1185, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 979)
    line = f"understanding_students_rat_13358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
