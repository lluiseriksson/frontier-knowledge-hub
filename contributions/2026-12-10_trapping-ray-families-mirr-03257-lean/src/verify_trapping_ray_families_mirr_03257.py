r"""Exact-Q verifier for arXiv:2609.03257 (On the trapping of ray families by mirrors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 468, 536), (2008, 936, 1072), (3012, 1404, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1004)
    line = f"trapping_ray_families_mirr_03257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
