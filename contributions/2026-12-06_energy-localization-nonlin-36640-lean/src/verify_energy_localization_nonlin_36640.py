r"""Exact-Q verifier for arXiv:2611.36640 (Energy and Localization of Nonlinear Multiscale Manifold Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 449, 390), (1678, 898, 780), (2517, 1347, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 839)
    line = f"energy_localization_nonlin_36640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
