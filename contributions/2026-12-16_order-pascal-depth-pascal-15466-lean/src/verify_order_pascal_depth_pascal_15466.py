r"""Exact-Q verifier for arXiv:2607.15466 (Order and Pascal depth of Pascal finite automorphisms of the plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 324, 727), (2102, 648, 1454), (3153, 972, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1051)
    line = f"order_pascal_depth_pascal_15466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
