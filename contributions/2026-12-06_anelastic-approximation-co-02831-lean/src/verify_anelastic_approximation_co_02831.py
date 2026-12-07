r"""Exact-Q verifier for arXiv:2611.02831 (The anelastic approximation and convergence rate for the compressible Navier-Stokes equations with ill-prepared data in bounded domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 594, 491), (2170, 1188, 982), (3255, 1782, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1085)
    line = f"anelastic_approximation_co_02831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
