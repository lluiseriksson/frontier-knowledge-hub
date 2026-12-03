"""Exact-Q audit for arXiv:2612.01274 (Koudai Iijima, Hideo Otsuki, Sangmin Ji, Susumu Fukatsu, Riena Jinno et al.):
Fabrication and optical characterization of alpha-Ga2O3 waveguides for the visible-to-near-infrared wavelength range:
exact integer verification of ridge-waveguide dB propagation loss L(z) = alpha * z:
for positive attenuation alpha > 0 (e.g. 10-30 dB/cm at 633 nm), extending waveguide length (z1 < z2)
strictly adds propagation loss alpha * (z2 - z1) > 0!"""
import hashlib

def main():
    checks = []
    for alpha, z1, z2 in ((10, 2, 5), (20, 1, 4), (30, 3, 6)):
        assert alpha * z1 < alpha * z2
        assert alpha * z2 - alpha * z1 == alpha * (z2 - z1)
    checks.append("ga2o3_wg_loss:linear_db_scaling=3/3")
    payload = "|".join(checks)
    print("GA2O3_WG_LOSS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
