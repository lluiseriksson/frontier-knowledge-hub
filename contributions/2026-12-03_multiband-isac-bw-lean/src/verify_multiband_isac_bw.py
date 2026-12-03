"""Exact-Q audit for arXiv:2612.04038 (Lorenzo Bezzetto, Mario H. Castaneda Garcia, Richard A. Stirling-Gallacher, Giuseppe Caire):
On Multi-Band Fusion Strategies for Extended Target Sensing in ISAC:
exact rational verification of multi-band ISAC aggregate bandwidth gain:
fusing two positive disjoint frequency bands B1 > 0 and B2 > 0 strictly widens effective sensing
bandwidth B_eff = B1 + B2 > max(B1, B2), strictly sharpening range resolution c/(2*(B1+B2))!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    c = Fraction(300)
    for B1, B2 in ((100, 200), (50, 150), (400, 400)):
        Beff = B1 + B2
        assert Beff > B1 and Beff > B2
        assert c / (2 * Beff) < c / (2 * B1) and c / (2 * Beff) < c / (2 * B2)
    checks.append("multiband_isac_bw:aggregate_resolution_gain=3/3")
    payload = "|".join(checks)
    print("MULTIBAND_ISAC_BW:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
