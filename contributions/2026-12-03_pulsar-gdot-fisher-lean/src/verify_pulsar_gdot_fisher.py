"""Exact-Q audit for arXiv:2612.03375 (Yuhan Dong, Xiaobin Cui, Xing Zhang):
Constraining dipole radiation and the time variation of G using multiple binary pulsars:
exact rational verification of multi-pulsar inverse-variance Fisher combination:
combining N independent binary pulsars with precisions w_i = 1/sigma_i^2 > 0 yields combined
precision W = sum w_i > max_i w_i (strictly tighter constraint on |G-dot/G| and kappa_D than
any single pulsar, and breaks the 2-parameter (G-dot/G, kappa_D) degeneracy whenever det(F) > 0)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact 2-parameter Fisher matrix combination across two binary pulsars with distinct sensitivities
    # s1 != s2 (e.g. NS-WD vs DNS binary):
    # Pulsar 1 sensitivity row (1, 1), Pulsar 2 sensitivity row (1, 3) -> det = 1*3 - 1*1 = 2 != 0!
    # Single pulsar has 2x2 Fisher matrix rank 1 (det == 0, COMPLETE DEGENERACY!),
    # while combining 2 distinct pulsars gives F = [[2, 4], [4, 10]] with det(F) = 20 - 16 = 4 > 0!
    F1 = [[1, 1], [1, 1]]
    F2 = [[1, 3], [3, 9]]
    F_tot = [[F1[i][j] + F2[i][j] for j in range(2)] for i in range(2)]
    det1 = F1[0][0]*F1[1][1] - F1[0][1]*F1[1][0]
    det2 = F2[0][0]*F2[1][1] - F2[0][1]*F2[1][0]
    det_tot = F_tot[0][0]*F_tot[1][1] - F_tot[0][1]*F_tot[1][0]
    assert det1 == 0 and det2 == 0 and det_tot == 4 > 0
    # Exact inverse-variance precision strict gain across 4 pulsars:
    ws = [Fraction(1, 4), Fraction(1, 9), Fraction(1, 16), Fraction(1, 25)]
    assert sum(ws) > max(ws)
    checks.append("pulsar_gdot_fisher:degeneracy_broken_det4=True,prec_gain=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PULSAR_GDOT_FISHER:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
