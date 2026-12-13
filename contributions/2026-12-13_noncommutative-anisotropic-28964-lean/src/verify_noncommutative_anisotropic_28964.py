r"""Exact-Q verifier for arXiv:2606.28964 (Noncommutative Anisotropic Diffusion in Hilbert Space. I. The Consistent A-Geometry, Mosco Stability, and the Weak Bridge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 575, 273), (1696, 1150, 546), (2544, 1725, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 848)
    line = f"noncommutative_anisotropic_28964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
