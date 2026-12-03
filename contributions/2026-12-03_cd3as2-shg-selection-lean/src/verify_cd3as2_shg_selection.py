"""Exact-Q audit for arXiv:2612.04011 (Semyon Germanskiy, Chris Reinhoffer, Sergey Kovalev, Jan-Christoph Deinert, Nilesh Awari, Min Chen):
Terahertz second harmonic generation by transient thermoelectric currents in centrosymmetric Cd3As2:
exact algebraic verification of the dipole Second-Harmonic Generation (SHG) centrosymmetry selection rule:
under spatial inversion (E -> -E, P -> -P), a quadratic polarization term P_2(E) = chi2 * E^2 is EVEN
(P_2(-E) == +P_2(E)), while inversion symmetry demands P_2(-E) == -P_2(E) -> 2 * chi2 * E^2 == 0 -> chi2 == 0!
Breaking inversion via a DC bias/thermoelectric current J_0 restores odd response P_3 ~ chi3 * J_0 * E^2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Check that for ANY nonzero field E, chi2*(-E)^2 == -chi2*E^2 forces chi2 == 0:
    for E in (Fraction(1), Fraction(2), Fraction(-3, 2)):
        for chi2 in (Fraction(-2), Fraction(0), Fraction(5)):
            sym_ok = (chi2 * ((-E) ** 2) == -(chi2 * (E ** 2)))
            assert sym_ok == (chi2 == 0)
    checks.append("cd3as2_shg_selection:inversion_forbids_chi2=9/9")
    payload = "|".join(checks)
    print("CD3AS2_SHG_SELECTION:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
