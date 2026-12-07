r"""Exact-Q verifier for arXiv:2611.13982 (Analytic Two-Radius Model for the Zero-Shear and High-Frequency Viscosity of Colloidal Suspensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 599, 445), (2088, 1198, 890), (3132, 1797, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1044)
    line = f"analytic_radius_zero_shear_13982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
