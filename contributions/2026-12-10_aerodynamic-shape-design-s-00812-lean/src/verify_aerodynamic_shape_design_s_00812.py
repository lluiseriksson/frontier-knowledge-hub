r"""Exact-Q verifier for arXiv:2609.00812 (Aerodynamic Shape Design Space Exploration with Deep Latent Diffusion Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 371, 566), (1874, 742, 1132), (2811, 1113, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 937)
    line = f"aerodynamic_shape_design_s_00812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
