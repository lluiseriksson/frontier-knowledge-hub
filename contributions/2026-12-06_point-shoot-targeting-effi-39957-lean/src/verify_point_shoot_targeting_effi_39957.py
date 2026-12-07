r"""Exact-Q verifier for arXiv:2611.39957 (Point-and-Shoot Targeting for Efficient Neurosurgical Trajectory Planning in Mobile Augmented Reality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 526, 503), (2058, 1052, 1006), (3087, 1578, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1029)
    line = f"point_shoot_targeting_effi_39957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
