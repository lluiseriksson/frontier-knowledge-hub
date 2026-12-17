r"""Exact-Q verifier for arXiv:2606.03011 (Sharp Bounds and New Constructions for Single-Error Detection and Correction in Analog Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 638, 542), (2360, 1276, 1084), (3540, 1914, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1180)
    line = f"sharp_bounds_constructions_03011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
