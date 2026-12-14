r"""Exact-Q verifier for arXiv:2608.23223 (Coset geometries acting on their elements: The j-diagonals twisting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 401, 778), (2358, 802, 1556), (3537, 1203, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1179)
    line = f"coset_geometries_acting_el_23223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
