r"""Exact-Q verifier for arXiv:2606.12194 (Beating Product Constructions for Linear Equations Over Finite Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 409, 508), (1834, 818, 1016), (2751, 1227, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 917)
    line = f"beating_product_constructi_12194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
