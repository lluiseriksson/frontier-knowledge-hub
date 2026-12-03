"""Exact-Q audit for arXiv:2612.04207 (Grzegorz Lukasz Tatkowski, Matthew Dubiel, Matthew Ian Hollister et al.):
Evaluation of Helium Cryogenic Plant Integration for Future Quantum Computing Data Centers:
exact rational verification of the Carnot minimum electrical work ratio W_min / Q_cold = (T_hot - T_cold) / T_cold
at liquid-helium precooling T_cold = 4 K, T_hot = 300 K (exact Carnot work factor 74 W/W!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Liquid helium T_cold = 4 K, room temp T_hot = 300 K:
    # Carnot minimum specific power W_min / Q_c = (300 - 4) / 4 = 296 / 4 = 74 (W electrical per W cooling at 4K)!
    T_hot, T_cold = Fraction(300), Fraction(4)
    carnot_ratio = (T_hot - T_cold) / T_cold
    assert carnot_ratio == Fraction(74)
    # Centralized cryo plant fixed overhead F = 500 + marginal c_plant = 10 vs distributed cryocoolers c_dist = 20:
    # For N > 50 dilution refrigerators, centralized cryo plant strictly saves cost (500 + 10*N < 20*N)!
    for N in range(51, 70):
        assert 500 + 10 * N < 20 * N
    checks.append(f"helium_cryo_qdc:carnot_4K={carnot_ratio},plant_wins_N51_69=19/19")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HELIUM_CRYO_QDC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
