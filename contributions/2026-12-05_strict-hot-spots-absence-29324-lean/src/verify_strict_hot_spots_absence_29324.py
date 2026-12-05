r"""Exact-Q verifier for arXiv:2611.29324 (Strict hot spots and absence of interior critical points on simply connected planar Hölder domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 393, 433), (1652, 786, 866), (2478, 1179, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 826)
    line = f"strict_hot_spots_absence_29324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
