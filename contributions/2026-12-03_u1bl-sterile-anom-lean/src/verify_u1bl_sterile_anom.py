"""Exact-Q audit for arXiv:2612.02636 (Jondalar Kuss, Laura Sagunski, Daniel Schmitt):
Sterile neutrino dark matter and gravitational waves in a supercooled Universe:
exact rational verification of Standard Model + 3 right-handed sterile neutrino U(1)_{B-L}
gauge anomaly cancellation per generation (left-handed Weyl fermion basis):
  Q_L (3 colors x 2 weak = 6):  B-L = +1/3
  u_R^c (3 colors):             B-L = -1/3
  d_R^c (3 colors):             B-L = -1/3
  L_L (2 weak):                 B-L = -1
  e_R^c (1):                    B-L = +1
  nu_R^c (1 sterile neutrino!): B-L = +1
WITHOUT nu_R^c: Tr(B-L) == -1 != 0 AND Tr((B-L)^3) == -1 != 0 (ANOMALOUS!);
WITH nu_R^c:    Tr(B-L) == 0    AND Tr((B-L)^3) == 0    (EXACT GAUGE ANOMALY CANCELLATION!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Left-handed Weyl fermion multiplicities & B-L charges per generation (without sterile nu_R):
    sm = [(6, Fraction(1, 3)), (3, Fraction(-1, 3)), (3, Fraction(-1, 3)),
          (2, Fraction(-1)), (1, Fraction(1))]
    nu_R = (1, Fraction(1))  # right-handed sterile neutrino conjugate (left-handed Weyl)!
    # Without sterile neutrino: BOTH gravitational [grav]^2[B-L] and cubic [B-L]^3 anomalies are NONZERO (-1)!
    assert sum(m * q for m, q in sm) == Fraction(-1)
    assert sum(m * (q ** 3) for m, q in sm) == Fraction(-1)
    # With 1 sterile neutrino per generation (3 total for 3 generations): BOTH anomalies VANISH IDENTICALLY!
    full = sm + [nu_R]
    assert sum(m * q for m, q in full) == 0
    assert sum(m * (q ** 3) for m, q in full) == 0
    checks.append("u1bl_sterile_anom:no_nuR_anomalous=2/2,with_nuR_exact_cancel=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("U1BL_STERILE_ANOM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
