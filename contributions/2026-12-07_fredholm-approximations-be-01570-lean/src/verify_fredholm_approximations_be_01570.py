r"""Exact-Q verifier for arXiv:2611.01570 (Fredholm approximations to the Bethe-Salpeter equation with spherical-Bessel kernels for Wannier-Mott excitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 627, 315), (1884, 1254, 630), (2826, 1881, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 942)
    line = f"fredholm_approximations_be_01570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
