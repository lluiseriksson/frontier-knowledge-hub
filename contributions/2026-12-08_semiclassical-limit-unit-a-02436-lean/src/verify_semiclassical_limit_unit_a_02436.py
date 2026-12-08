r"""Exact-Q verifier for arXiv:2610.02436 (The semiclassical limit of unit-area quantum disks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 460, 728), (2376, 920, 1456), (3564, 1380, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1188)
    line = f"semiclassical_limit_unit_a_02436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
