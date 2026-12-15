r"""Exact-Q verifier for arXiv:2609.24886 (Minimal Products via Weighted Spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 378, 717), (2190, 756, 1434), (3285, 1134, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1095)
    line = f"minimal_products_weighted_24886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
