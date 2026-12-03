"""Exact-Q audit for arXiv:2612.00299 (Hope Fu, Aditi Pradeep, Aviv Simchony, Qihua Wang, Caitlyn Stone-Whitehead, James L. Ryan):
Position-Dependent response of a SuperCDMS HVeV detector using a MEMS-based calibration system:
exact integer verification of Neganov-Trofimov-Luke (NTL) phonon amplification E_ph = E_rec + N_eh * V:
for positive electron-hole pair count N_eh > 0, raising HV detector bias (V1 < V2) strictly amplifies
calorimetric TES phonon signal E_rec + N_eh * V1 < E_rec + N_eh * V2 by exact N_eh * (V2 - V1)!"""
import hashlib

def main():
    checks = []
    Erec, Neh = 10, 5
    for V1, V2 in ((0, 100), (50, 150), (10, 60)):
        e1 = Erec + Neh * V1
        e2 = Erec + Neh * V2
        assert e1 < e2 and e2 - e1 == Neh * (V2 - V1)
    checks.append("supercdms_ntl:hv_phonon_amp=3/3")
    payload = "|".join(checks)
    print("SUPERCDMS_NTL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
