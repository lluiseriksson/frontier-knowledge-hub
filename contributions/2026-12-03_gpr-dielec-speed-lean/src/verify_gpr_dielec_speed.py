"""Exact-Q audit for arXiv:2612.03670 (Yuxin Liu, Pu Yang, Deshan Feng, Zhengyang Fang, Xun Wang, Bin Zhang):
Adaptive Anisotropic Gaussian Reparameterization for Ground-Penetrating Radar Full-Waveform Inversion:
exact rational verification of subsurface GPR electromagnetic wave-speed dielectric slowing v^2 = c^2 / eps_r:
in soil/rock with relative permittivity eps_r > 1 (e.g. dry sand 4, wet clay 16), wave speed squared
is strictly slowed below vacuum c^2, and higher permittivity eps2 > eps1 strictly reduces v^2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    c = Fraction(30)  # cm/ns
    for e1, e2 in ((Fraction(1), Fraction(4)), (Fraction(4), Fraction(16)), (Fraction(9), Fraction(25))):
        assert 0 < (c * c) / e2 < (c * c) / e1 <= c * c
    checks.append("gpr_dielec_speed:subsurface_slowing=3/3")
    payload = "|".join(checks)
    print("GPR_DIELEC_SPEED:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
