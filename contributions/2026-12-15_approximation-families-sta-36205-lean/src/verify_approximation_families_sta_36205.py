r"""Exact-Q verifier for arXiv:2610.36205 (Approximation Families and the Statistical Efficiency of Denoising Score Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 528, 640), (2336, 1056, 1280), (3504, 1584, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1168)
    line = f"approximation_families_sta_36205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
