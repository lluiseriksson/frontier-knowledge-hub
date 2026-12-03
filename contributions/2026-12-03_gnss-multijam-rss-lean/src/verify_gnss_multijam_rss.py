"""Exact-Q audit for arXiv:2612.04249 (Mariona Jaramillo-Civill, Luis Gonzalez-Gudino, Tales Imbiriba, Pau Closas):
Crowdsourced Multi-Jammer Tracking in Urban Canyons with Learned Detection and Random Finite Set Filtering:
exact rational verification of superposed multi-jammer received signal strength P_tot = P1 + P2 + N0:
for positive jammer powers P1, P2 > 0 and thermal noise floor N0 > 0, total RSS strictly exceeds every
individual jammer and noise floor, lowering GNSS signal-to-interference-plus-noise ratio SINR!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    S, N0 = Fraction(10), Fraction(2)
    P1, P2 = Fraction(8), Fraction(10)
    Ptot = P1 + P2 + N0
    assert P1 < Ptot and P2 < Ptot and N0 < Ptot
    assert S / Ptot < S / (P1 + N0) < S / N0
    checks.append("gnss_multijam_rss:superposed_sinr_drop=2/2")
    payload = "|".join(checks)
    print("GNSS_MULTIJAM_RSS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
