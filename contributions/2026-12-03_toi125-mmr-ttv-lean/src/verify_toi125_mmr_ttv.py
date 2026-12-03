"""Exact-Q audit for arXiv:2612.02068 (L. Naponiello, P. Leonardi, G. Pichierri, M. Valatsou, M. Damasso, C. Dorn):
Transit timing variations and a fourth sub-Neptune in the near-resonant system TOI-125:
exact rational verification of near-2:1 mean-motion-resonance (MMR) period-ratio detuning:
with inner/outer periods P_b = 465/100 d and P_c = 915/100 d (TOI-125 b, c), the period ratio
P_c / P_b lies just short of 2:1 (P_c < 2 * P_b), so detuning Delta = (P_c / (2 * P_b)) - 1 < 0,
with exact TTV super-period P_TTV = 1 / |2/P_c - 1/P_b| = (P_b * P_c) / |2*P_b - P_c| > P_c!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Pb = Fraction(465, 100)
    Pc = Fraction(915, 100)
    assert Pc < 2 * Pb
    Delta = Pc / (2 * Pb) - 1
    assert Fraction(-1, 20) < Delta < 0
    P_ttv = (Pb * Pc) / (2 * Pb - Pc)
    assert P_ttv > 30 * Pc  # long TTV super-period > 30 orbits of planet c!
    checks.append(f"toi125_mmr_ttv:detuning={Delta},P_ttv_gt_30Pc=1/1")
    payload = "|".join(checks)
    print("TOI125_MMR_TTV:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
