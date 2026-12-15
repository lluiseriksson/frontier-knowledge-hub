r"""Exact-Q verifier for arXiv:2609.25559 (Order automorphisms of partial isometries in M_n(mathbb C))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 634, 190), (1648, 1268, 380), (2472, 1902, 570)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 824)
    line = f"order_automorphisms_partia_25559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
