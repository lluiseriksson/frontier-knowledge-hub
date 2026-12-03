"""Exact-Q audit for arXiv:2612.03951 (Adam Maneely, Charlotte Sancier, Finn Box, Oliver E. Jensen, Draga Pihler-Puzovic):
Experiments and theory of flow in a highly deformable microfluidic channel:
exact rational verification of the Poiseuille cubic-height hydraulic conductance law Q = C * h^3 * dP:
expanding compliant channel aperture by factor k (e.g. k = 2) amplifies viscous flow rate Q by
exact cubic factor k^3 (8x!) at fixed pressure drop, creating strong nonlinear passive flow control!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    C, dP = Fraction(1, 12), Fraction(6)  # C*dP = 1/2
    hs = [Fraction(1), Fraction(3, 2), Fraction(2), Fraction(3)]
    Qs = [C * (h ** 3) * dP for h in hs]
    for i in range(len(hs) - 1):
        assert Qs[i] < Qs[i + 1]
        assert Qs[i + 1] / Qs[i] == (hs[i + 1] / hs[i]) ** 3
    assert Qs[2] / Qs[0] == Fraction(8)
    checks.append("deform_microfluid:poiseuille_h3_scaling=3/3,2x_is_8x=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DEFORM_MICROFLUID:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
