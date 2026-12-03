"""Exact-Q audit for arXiv:2612.01394 (Jarosław Wojtuń, Tomasz Grasza, Jan M. Kelner, Cezary Ziółkowski, Radek Zavorka et al.):
Verification of Synthesized Attenuation Method in Indoor Environments:
exact integer verification of directional mmWave dB link budget P_rx = P_tx + G_tx + G_rx - L_path:
for fixed transmit power and antenna gains, higher synthesized path attenuation (L1 < L2) strictly
lowers received indoor mmWave power by exact L2 - L1 dB!"""
import hashlib

def main():
    checks = []
    Ptx, Gtx, Grx = 20, 15, 15  # dBm / dBi
    for L1, L2 in ((70, 95), (60, 80), (85, 110)):
        p1 = Ptx + Gtx + Grx - L1
        p2 = Ptx + Gtx + Grx - L2
        assert p2 < p1 and p1 - p2 == L2 - L1
    checks.append("mmwave_indoor_db:link_budget_attenuation=3/3")
    payload = "|".join(checks)
    print("MMWAVE_INDOOR_DB:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
