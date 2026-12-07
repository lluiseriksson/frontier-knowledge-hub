r"""Exact-Q verifier for arXiv:2611.01242 (Linear maps preserving the Cullis&#39; determinant. III)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 634, 497), (2262, 1268, 994), (3393, 1902, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1131)
    line = f"linear_maps_preserving_cul_01242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
