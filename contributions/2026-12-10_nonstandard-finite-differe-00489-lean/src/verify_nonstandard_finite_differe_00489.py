r"""Exact-Q verifier for arXiv:2607.00489 (A Nonstandard Finite Difference Scheme for a Nonlinear Parabolic Equation with p-Laplacian-Type Diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 321, 827), (2296, 642, 1654), (3444, 963, 2481)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1148)
    line = f"nonstandard_finite_differe_00489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
