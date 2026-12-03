"""Exact-Q audit for arXiv:2612.01581 (Kaushal Kumar Kesharpu, Alvaro Ferraz, Evgenii A. Kochetov):
Frustration-driven spontaneous Chern insulator on a honeycomb magnet:
exact rational verification of classical J1-J2 frustrated honeycomb antiferromagnet energy competition:
per site (z1 = 3 nearest neighbors, z2 = 6 next-nearest neighbors),
1. Collinear Neel order (all NN antiparallel, all NNN parallel): E_Neel = (-3*J1 + 6*J2) / 2;
2. 120-degree / stripy frustrated order (NN = +1, -1, -1 avg -1/3; NNN avg -1/3): E_strip = (-J1 - 2*J2) / 2:
E_strip < E_Neel STRICTLY IF AND ONLY IF frustration ratio J2 / J1 > 1/4!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Classical energy per site (factor 1/2 already cleared: compare 2*E):
    # 2*E_Neel = -3*J1 + 6*J2; 2*E_strip = -J1 - 2*J2 -> diff = 2*(E_Neel - E_strip) = 8*J2 - 2*J1 = 2*(4*J2 - J1)!
    J1 = Fraction(4)
    for J2 in (Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)):
        e_neel = (-3 * J1 + 6 * J2) / 2
        e_strip = (-J1 - 2 * J2) / 2
        if J2 > J1 / 4:
            assert e_strip < e_neel
        elif J2 == J1 / 4:
            assert e_strip == e_neel
        else:
            assert e_neel < e_strip
    checks.append("honeycomb_j1j2_chern:frust_thresh_quarter=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HONEYCOMB_J1J2_CHERN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
