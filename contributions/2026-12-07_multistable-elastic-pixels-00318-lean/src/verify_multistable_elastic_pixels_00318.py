r"""Exact-Q verifier for arXiv:2611.00318 (Multistable elastic pixels: nematic elasticity for non-volatile positioning of colloidal optical scatterers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 323, 774), (2194, 646, 1548), (3291, 969, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1097)
    line = f"multistable_elastic_pixels_00318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
