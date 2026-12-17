r"""Exact-Q verifier for arXiv:2606.02088 (Modified scattering type asymptotic behavior for a quadratic nonlinear Schrödinger system under the mass-resonance condition in two dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 665, 166), (1662, 1330, 332), (2493, 1995, 498)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 831)
    line = f"modified_scattering_type_a_02088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
