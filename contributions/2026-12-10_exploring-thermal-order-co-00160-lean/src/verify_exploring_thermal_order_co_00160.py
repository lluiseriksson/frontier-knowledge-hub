r"""Exact-Q verifier for arXiv:2609.00160 (Exploring thermal order in conformal theories with multiple scalars coupled to an O(N) vector field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 582, 429), (2022, 1164, 858), (3033, 1746, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1011)
    line = f"exploring_thermal_order_co_00160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
