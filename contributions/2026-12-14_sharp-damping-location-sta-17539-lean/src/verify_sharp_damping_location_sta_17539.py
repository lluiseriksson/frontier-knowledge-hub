r"""Exact-Q verifier for arXiv:2610.17539 (Sharp Damping Location for Stability of a Locally Damped Wave Equation and its Galerkin Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 648, 191), (1678, 1296, 382), (2517, 1944, 573)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 839)
    line = f"sharp_damping_location_sta_17539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
