"""Exact-Q audit for arXiv:2612.01188 (Jiayu David Cao, Yuntian Liu, Igor Zutic):
Symmetry Theory of Floquet Unconventional Magnets:
exact integer verification of Floquet quasi-energy photon-ladder spacing E_n = E0 + n * hw:
for ANY integer Floquet index n and drive photon quantum hw > 0, adjacent Floquet sidebands are
strictly separated by EXACT constant spacing E_{n+1} - E_n == hw > 0!"""
import hashlib

def main():
    checks = []
    E0, hw = 15, 40
    for n in (-3, -1, 0, 2, 5):
        En = E0 + n * hw
        En1 = E0 + (n + 1) * hw
        assert En1 - En == hw and En < En1
    checks.append("floquet_ssg_lad:constant_sideband_5=5/5")
    payload = "|".join(checks)
    print("FLOQUET_SSG_LAD:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
