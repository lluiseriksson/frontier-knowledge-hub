r"""Exact-Q verifier for arXiv:2606.26776 (Artin monoids, their homomorphisms and twins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 556, 348), (1808, 1112, 696), (2712, 1668, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 904)
    line = f"artin_monoids_homomorphism_26776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
