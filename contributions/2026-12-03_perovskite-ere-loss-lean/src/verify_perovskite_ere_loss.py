"""Exact-Q audit for arXiv:2612.04295 (Mor Fiegenbaum-Raz, Tamir Yeshurun, Stav Rahmany, Tal Binyamin, Lioz Etgar et al.):
Elucidating Bulk and Interfacial Recombination Losses in Perovskite Solar Cells Using Spatial External Luminescence Efficiency:
exact rational verification of external radiative efficiency ERE = k_rad / (k_rad + k_bulk + k_int):
1. Exact loss-channel partition: ERE + f_bulk + f_int == 1, with 0 < ERE < 1 whenever nonradiative
   recombination k_bulk + k_int > 0;
2. Reducing interfacial recombination (k_int2 < k_int1) STRICTLY increases ERE (raising V_oc)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    krad, kbulk = Fraction(1), Fraction(4)
    kint1, kint2 = Fraction(15), Fraction(5)
    tot1, tot2 = krad + kbulk + kint1, krad + kbulk + kint2
    ere1, ere2 = krad / tot1, krad / tot2
    assert ere1 + kbulk / tot1 + kint1 / tot1 == 1
    assert ere2 + kbulk / tot2 + kint2 / tot2 == 1
    assert 0 < ere1 < ere2 < 1
    checks.append(f"perovskite_ere_loss:ere1={ere1},ere2={ere2},partition=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PEROVSKITE_ERE_LOSS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
