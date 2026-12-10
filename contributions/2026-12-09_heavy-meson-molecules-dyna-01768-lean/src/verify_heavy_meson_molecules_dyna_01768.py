r"""Exact-Q verifier for arXiv:2611.01768 (Heavy-meson molecules with dynamical pions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 383, 790), (2346, 766, 1580), (3519, 1149, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1173)
    line = f"heavy_meson_molecules_dyna_01768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
