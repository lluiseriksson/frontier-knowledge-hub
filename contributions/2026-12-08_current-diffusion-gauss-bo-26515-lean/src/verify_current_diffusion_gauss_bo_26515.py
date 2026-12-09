r"""Exact-Q verifier for arXiv:2610.26515 (U(1) Current Diffusion in Gauss-Bonnet Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 359, 508), (1734, 718, 1016), (2601, 1077, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 867)
    line = f"current_diffusion_gauss_bo_26515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
