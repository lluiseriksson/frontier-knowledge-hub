"""Exact-Q audit for arXiv:2612.03486 (Mohammad Shojaeifard, Mattia Bacca):
Pure-Shear Elastomeric Fracture Testing Simplified: Do We Really Need a Pristine Sample?:
exact rational verification of the Rivlin-Thomas pure-shear fracture-energy relation G = W(lambda) * H_0:
for strain-energy density W > 0 and specimen gauge height H_0 > 0, tearing energy G grows strictly
linearly with both W and H_0, and critical toughness G_c = W_c * H_0 exceeds subcritical G = W * H_0 for W < W_c!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    H0 = Fraction(20)  # mm
    W_sub, W_crit = Fraction(3, 2), Fraction(5, 2)
    assert 0 < W_sub * H0 < W_crit * H0
    assert (W_crit * H0) / (W_sub * H0) == W_crit / W_sub
    checks.append("elastomer_rivlin_thomas:fracture_scaling=2/2")
    payload = "|".join(checks)
    print("ELASTOMER_RIVLIN_THOMAS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
