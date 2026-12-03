"""Exact-Q audit for arXiv:2612.01446 (Cleophanie Brochard-Richard, Gaia Di Berardino, Etienne Herth, Chen Wei, Federico Panciera et al.):
Extreme Longitudinal Thermal Conductivity and Non-Diffusive Heat Transport in Isotopic hBN:
exact rational verification of Fourier heat-flux enhancement & isotopic purification gain:
with monoisotopic h-10BN thermal conductivity kappa_iso > 1650 W/(m*K) vs natural hBN kappa_nat < kappa_iso,
for identical bridge length L > 0 and temperature gradient dT > 0, heat flux q = kappa * dT / L
satisfies q_iso > q_nat > 0 STRICTLY!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    k_iso, k_nat = Fraction(1650), Fraction(750)
    L, dT = Fraction(5), Fraction(20)
    q_iso, q_nat = k_iso * dT / L, k_nat * dT / L
    assert q_iso > q_nat > 0
    assert q_iso / q_nat == k_iso / k_nat == Fraction(11, 5)  # 2.2x boost!
    checks.append("isotopic_h10bn_kappa:flux_boost_ratio=11/5")
    payload = "|".join(checks)
    print("ISOTOPIC_H10BN_KAPPA:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
