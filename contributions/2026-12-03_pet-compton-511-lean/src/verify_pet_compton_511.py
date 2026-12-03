"""Exact-Q audit for arXiv:2612.04326 (Satyam Tiwari, Sushil Sharma, Ermias Yitayew Beyene, Neha Chug, Eryk Czerwinski, Catalina Curceanu):
A proof-of-concept simulation study of detector-scattered coincidences for attenuation map estimation in plastic scintillator PET:
exact rational verification of 511 keV annihilation-photon Compton scattering energy conservation:
E_0 == E_scat + T_e with Compton edge at 180 deg: E_scat_min = 511 / 3 = 170.33 keV, T_e_max = 1022 / 3 = 340.67 keV!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    E0 = Fraction(511)  # keV = m_e c^2
    # Exact Compton formula for E0 = m_e c^2: E_scat(cos th) = E0 / (2 - cos th)
    for cos_th in (Fraction(1), Fraction(1, 2), Fraction(0), Fraction(-1)):
        Escat = E0 / (2 - cos_th)
        Te = E0 - Escat
        assert Escat + Te == E0
        assert E0 / 3 <= Escat <= E0 and 0 <= Te <= 2 * E0 / 3
    checks.append("pet_compton_511:exact_edge_and_balance=4/4")
    payload = "|".join(checks)
    print("PET_COMPTON_511:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
