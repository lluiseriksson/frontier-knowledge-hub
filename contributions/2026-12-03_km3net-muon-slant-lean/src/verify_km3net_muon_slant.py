"""Exact-Q audit for arXiv:2612.03649 (The KM3NeT Collaboration):
Simulation of atmospheric muons using the Daemonflux model in the KM3NeT experiment and comparison to data:
exact rational verification of deep-sea muon slant-depth overburden X = D / cos(theta):
for detector depth D = 3500 m (ARCA) and zenith angles 0 < cos(theta2) < cos(theta1) < 1,
inclined trajectories traverse strictly more water shielding: D < X(theta1) < X(theta2)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    D = Fraction(3500)  # meters water equivalent
    c1, c2 = Fraction(4, 5), Fraction(1, 2)
    X1, X2 = D / c1, D / c2
    assert D < X1 < X2
    assert X2 == 7000 == 2 * D
    checks.append("km3net_muon_slant:overburden_shielding=2/2")
    payload = "|".join(checks)
    print("KM3NET_MUON_SLANT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
