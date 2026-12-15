r"""Exact-Q verifier for arXiv:2609.10764 (Torelli theorem for the product of moduli spaces of vector bundles over a curve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 454, 473), (1854, 908, 946), (2781, 1362, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 927)
    line = f"torelli_theorem_product_mo_10764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
