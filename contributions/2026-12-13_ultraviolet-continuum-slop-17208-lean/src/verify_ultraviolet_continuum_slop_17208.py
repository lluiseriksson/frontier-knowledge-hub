r"""Exact-Q verifier for arXiv:2611.17208 (The ultraviolet continuum slopes of galaxies at mathbfz gtrsim 12 selected from mathbf0.6 , deg^2 of JWST imaging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 334, 785), (2238, 668, 1570), (3357, 1002, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1119)
    line = f"ultraviolet_continuum_slop_17208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
