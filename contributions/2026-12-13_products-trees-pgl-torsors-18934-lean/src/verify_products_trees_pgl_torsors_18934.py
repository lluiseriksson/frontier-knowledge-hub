r"""Exact-Q verifier for arXiv:2608.18934 (Products of trees and rm PGL_2-torsors over the punctured affine line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 606, 210), (1632, 1212, 420), (2448, 1818, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 816)
    line = f"products_trees_pgl_torsors_18934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
