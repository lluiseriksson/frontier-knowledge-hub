"""Exact-Q audit for arXiv:2612.03714 (João Su, Pedro Valente, Pedro Rito, Duarte Raposo, Susana Sargento):
A Scalable Mobility-Aware Network Digital Twin for Full-Stack Beyond 5G Experimentation:
exact rational verification of urban mobile cell-dwell time T_dwell = D / v:
for cell coverage diameter D > 0, higher vehicle speed (0 < v1 < v2) strictly shortens
gNodeB cell residence time D / v2 < D / v1, accelerating handover frequency!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    D = Fraction(600)  # meters cell diameter
    for v1, v2 in ((10, 30), (5, 20), (15, 25)):
        assert 0 < D / v2 < D / v1
    checks.append("ndt_5g_dwell:speed_residence_drop=3/3")
    payload = "|".join(checks)
    print("NDT_5G_DWELL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
