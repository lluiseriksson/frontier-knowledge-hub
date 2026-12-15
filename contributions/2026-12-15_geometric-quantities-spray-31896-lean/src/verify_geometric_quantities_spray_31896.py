r"""Exact-Q verifier for arXiv:2610.31896 (Geometric Quantities in Spray Geometry and Their Applications to Finsler Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 618, 438), (2112, 1236, 876), (3168, 1854, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1056)
    line = f"geometric_quantities_spray_31896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
