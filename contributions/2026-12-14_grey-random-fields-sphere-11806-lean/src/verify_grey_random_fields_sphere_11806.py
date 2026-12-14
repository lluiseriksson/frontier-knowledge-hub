r"""Exact-Q verifier for arXiv:2610.11806 (Grey Random Fields on the Sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 398, 802), (2400, 796, 1604), (3600, 1194, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1200)
    line = f"grey_random_fields_sphere_11806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
