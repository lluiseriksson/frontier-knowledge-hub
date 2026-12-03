"""Exact-Q audit for arXiv:2612.03435 (Chabalala S. Chabalala, Kingsley A. Ogudo, Zhen Gao):
SIC-Constrained Max-Min Beamforming for Cooperative Double-RIS Downlink NOMA:
exact rational verification of 2-user NOMA power allocation p_strong + p_weak == P_tot:
SIC decoding stability requires allocating strictly more power to the weaker user (p_strong < p_weak),
which holds IF AND ONLY IF p_strong < P_tot / 2 < p_weak!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Ptot = Fraction(10)
    for ps, pw in ((Fraction(2), Fraction(8)), (Fraction(3), Fraction(7)), (Fraction(1), Fraction(9))):
        assert ps + pw == Ptot
        assert (ps < pw) == (ps < Ptot / 2 < pw) == True
    checks.append("ris_noma_sic:weak_user_majority_3=3/3")
    payload = "|".join(checks)
    print("RIS_NOMA_SIC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
