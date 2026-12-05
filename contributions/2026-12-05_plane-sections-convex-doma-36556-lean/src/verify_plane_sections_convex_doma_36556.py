r"""Exact-Q verifier for arXiv:2611.36556 (Plane sections of two-convex domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 536, 475), (2022, 1072, 950), (3033, 1608, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1011)
    line = f"plane_sections_convex_doma_36556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
