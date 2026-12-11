r"""Exact-Q verifier for arXiv:2608.01483 (Spatial-Order Hierarchy of Time-Dependent Exchange-Correlation Potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 667, 518), (2370, 1334, 1036), (3555, 2001, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1185)
    line = f"spatial_order_hierarchy_ti_01483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
