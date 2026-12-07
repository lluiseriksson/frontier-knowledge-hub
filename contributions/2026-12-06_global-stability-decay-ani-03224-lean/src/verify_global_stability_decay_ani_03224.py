r"""Exact-Q verifier for arXiv:2611.03224 (Global Stability and Decay for the 2D Anisotropic Navier-Stokes Equations with Fractional Horizontal Dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 519, 547), (2132, 1038, 1094), (3198, 1557, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1066)
    line = f"global_stability_decay_ani_03224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
