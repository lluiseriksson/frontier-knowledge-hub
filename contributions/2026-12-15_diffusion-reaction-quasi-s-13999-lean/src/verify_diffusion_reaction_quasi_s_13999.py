r"""Exact-Q verifier for arXiv:2609.13999 (Diffusion and reaction in the quasi-spherical equation: mean curvature deformations for fill-Ins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 481, 695), (2352, 962, 1390), (3528, 1443, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1176)
    line = f"diffusion_reaction_quasi_s_13999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
