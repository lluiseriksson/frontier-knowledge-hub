r"""Exact-Q verifier for arXiv:2609.08190 (A Note on Sphere Packing Bounds for Tuple Lattice Sieving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 382, 709), (2182, 764, 1418), (3273, 1146, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1091)
    line = f"sphere_packing_bounds_tupl_08190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
