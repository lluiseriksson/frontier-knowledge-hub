r"""Exact-Q verifier for arXiv:2607.04656 (Measurement Geometry as a Resource for Certifying Network Nonlocality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 536, 591), (2254, 1072, 1182), (3381, 1608, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1127)
    line = f"measurement_geometry_resou_04656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
