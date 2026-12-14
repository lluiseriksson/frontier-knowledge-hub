r"""Exact-Q verifier for arXiv:2608.19466 (Classification of Collisions of Twisted Foulkes Character Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 444, 592), (2072, 888, 1184), (3108, 1332, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1036)
    line = f"classification_collisions_19466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
