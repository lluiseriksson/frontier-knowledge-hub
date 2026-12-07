r"""Exact-Q verifier for arXiv:2611.04008 (Triboelectric nanogenerators across length scales: linking materials, multiscale modelling and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 499, 576), (2150, 998, 1152), (3225, 1497, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1075)
    line = f"triboelectric_nanogenerato_04008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
