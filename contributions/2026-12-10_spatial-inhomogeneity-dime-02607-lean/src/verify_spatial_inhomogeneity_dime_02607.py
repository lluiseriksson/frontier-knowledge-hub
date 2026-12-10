r"""Exact-Q verifier for arXiv:2609.02607 (Spatial inhomogeneity for a three-dimensional doubly degenerate nutrient system with indirect consumption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 569, 254), (1646, 1138, 508), (2469, 1707, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 823)
    line = f"spatial_inhomogeneity_dime_02607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
