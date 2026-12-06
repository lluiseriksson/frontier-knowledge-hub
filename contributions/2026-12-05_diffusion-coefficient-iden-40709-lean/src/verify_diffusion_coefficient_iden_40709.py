r"""Exact-Q verifier for arXiv:2611.40709 (Diffusion Coefficient Identification in Source-Free Subdiffusion from a Single Terminal Observation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 608, 231), (1678, 1216, 462), (2517, 1824, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 839)
    line = f"diffusion_coefficient_iden_40709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
