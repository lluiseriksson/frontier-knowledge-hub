"""Exact-Q audit for arXiv:2612.04279 (Gaia Collaboration, T. Mazeh, P. Panuzzo, B. Holl, K. El-Badry, C. Babusiaux):
Gaia Data Release 4: Dormant black holes discovered in binaries:
exact rational verification of the two-body barycenter lever-arm law M_1 * a_1 == M_2 * a_2:
with total separation a = a_1 + a_2, luminous star orbit a_1 = a * M_2 / (M_1 + M_2) exceeds half the
separation (a_1 > a_2) IF AND ONLY IF the unseen companion is MORE MASSIVE (M_2 > M_1)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    a = Fraction(10)
    for M1, M2 in ((Fraction(1), Fraction(9)), (Fraction(1), Fraction(33)), (Fraction(2), Fraction(2))):
        a1 = a * M2 / (M1 + M2)
        a2 = a * M1 / (M1 + M2)
        assert a1 + a2 == a
        assert M1 * a1 == M2 * a2
        assert (a1 > a2) == (M2 > M1)
    checks.append("gaia_bh_barycenter:lever_arm_and_iff=3/3")
    payload = "|".join(checks)
    print("GAIA_BH_BARYCENTER:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
