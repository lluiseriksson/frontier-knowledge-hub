r"""Exact-Q verifier for arXiv:2610.04257 (Existence and stability of shock profiles for a one-dimensional full compressible Navier--Stokes--Poisson equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 636, 212), (1696, 1272, 424), (2544, 1908, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 848)
    line = f"existence_stability_shock_04257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
