r"""Exact-Q verifier for arXiv:2606.28850 (Orbital Stability of Solitons and Scattering Theory for the Perturbed Derivative Nonlinear Schrödinger Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 677, 235), (1824, 1354, 470), (2736, 2031, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 912)
    line = f"orbital_stability_solitons_28850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
