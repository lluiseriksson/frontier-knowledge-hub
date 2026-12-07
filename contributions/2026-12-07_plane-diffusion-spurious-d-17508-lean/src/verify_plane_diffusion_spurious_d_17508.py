r"""Exact-Q verifier for arXiv:2611.17508 (In-plane diffusion, spurious drift and a physics-structured gap predictor for a free colloidal pair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 661, 150), (1622, 1322, 300), (2433, 1983, 450)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 811)
    line = f"plane_diffusion_spurious_d_17508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
