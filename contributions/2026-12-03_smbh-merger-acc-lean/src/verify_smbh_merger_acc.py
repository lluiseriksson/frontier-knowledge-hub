"""Exact-Q audit for arXiv:2612.02588 (Julia M. Comerford, Maggie C. Huber):
Supermassive Black Hole Accretion Rates and Mass Growth During Galaxy Mergers:
exact rational verification of Soltan's radiative-efficiency SMBH accretion mass-energy partition:
given accreted gas mass dM_acc > 0 and radiative efficiency eps in (0, 1) (standard thin disk eps = 1/10),
mass radiated as AGN luminosity is dM_rad = eps * dM_acc and mass added to the black hole is
dM_BH = (1 - eps) * dM_acc, satisfying exact conservation dM_rad + dM_BH == dM_acc,
strict positivity 0 < dM_BH < dM_acc, and exact luminosity-to-growth ratio dM_rad / dM_BH == eps / (1 - eps)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    dM = Fraction(100)  # solar masses / yr
    for eps in (Fraction(6, 100), Fraction(1, 10), Fraction(3, 10), Fraction(42, 100)):
        m_rad = eps * dM
        m_bh = (1 - eps) * dM
        assert m_rad + m_bh == dM
        assert 0 < m_rad < dM and 0 < m_bh < dM
        assert m_rad / m_bh == eps / (1 - eps)
    checks.append("smbh_merger_acc:soltan_partition=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SMBH_MERGER_ACC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
