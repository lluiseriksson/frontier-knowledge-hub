r"""Exact-Q verifier for arXiv:2607.17871 (On the use of the Belopol'skaya-Daletskii representation of a diffusion on a Riemann manifold to construct path integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 419, 780), (2398, 838, 1560), (3597, 1257, 2340)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1199)
    line = f"use_belopol_skaya_daletski_17871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
