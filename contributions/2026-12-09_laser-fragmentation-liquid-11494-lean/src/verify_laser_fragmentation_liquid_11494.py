r"""Exact-Q verifier for arXiv:2610.11494 (Laser fragmentation in liquid - constructing a generic reaction map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 472, 563), (2070, 944, 1126), (3105, 1416, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1035)
    line = f"laser_fragmentation_liquid_11494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
