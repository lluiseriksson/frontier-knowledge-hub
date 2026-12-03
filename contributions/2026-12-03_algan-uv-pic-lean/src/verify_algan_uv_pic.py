"""Exact-Q audit for arXiv:2612.02299 (Richard Soref):
Significant New Applications of AlGaN/Sapphire UV-A/UV-B/UV-C Photonic-and-Optoelectronic Integrated Circuit Chips:
exact rational verification of Planck-Einstein UV photon energy ordering E = hc / lambda across
AlGaN UV photonic bands (210-400 nm):
UV-C (210-280 nm) > UV-B (280-315 nm) > UV-A (315-400 nm), with hc = 1240 eV*nm giving
E(210 nm) = 1240/210 > E(280 nm) = 1240/280 > E(315 nm) = 1240/315 > E(400 nm) = 31/10 eV!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    hc = Fraction(1240)  # eV * nm
    lams = [Fraction(210), Fraction(280), Fraction(315), Fraction(400)]
    Es = [hc / lam for lam in lams]
    for i in range(len(Es) - 1):
        assert Es[i] > Es[i + 1] > 0
    assert Es[-1] == Fraction(31, 10)  # 3.1 eV at 400 nm
    assert Es[0] > Fraction(59, 10)    # > 5.9 eV at 210 nm!
    checks.append("algan_uv_pic:uvc_gt_uvb_gt_uva=3/3,band_edges=2/2")
    payload = "|".join(checks)
    print("ALGAN_UV_PIC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
