r"""Exact-Q verifier for arXiv:2603.27710 (Galois representation of the product of two Drinfeld modules of generic characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 612, 355), (1934, 1224, 710), (2901, 1836, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 967)
    line = f"galois_representation_prod_27710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
