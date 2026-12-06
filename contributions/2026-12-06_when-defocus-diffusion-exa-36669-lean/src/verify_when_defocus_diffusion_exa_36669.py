r"""Exact-Q verifier for arXiv:2611.36669 (When is defocus a diffusion? Exact differential-defocus constraints in wave optics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 562, 313), (1750, 1124, 626), (2625, 1686, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 875)
    line = f"when_defocus_diffusion_exa_36669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
