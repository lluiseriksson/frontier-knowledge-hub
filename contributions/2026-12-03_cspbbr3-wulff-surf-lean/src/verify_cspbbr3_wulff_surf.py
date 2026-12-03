"""Exact-Q audit for arXiv:2612.04144 (T. Demchuk, A. Stelmakh, M. Kopcha, R. Melnyk, Ya. Patsahan, M. I. Bodnarchuk):
Surface free energy of CsPbBr3 perovskites from molecular simulations:
exact rational verification of cuboid nanocrystal surface free energy and Wulff optimal aspect ratio:
for square-base cuboid (L x L x h) with facet tensions g_top > 0, g_side > 0 and fixed volume V = L^2 * h:
E_surf = 2 * L^2 * g_top + 4 * L * h * g_side > 0, and by AM-GM (3-term),
(E_surf / 3)^3 >= (2 * L^2 * g_top) * (2 * L * h * g_side)^2 = 8 * V^2 * g_top * g_side^2,
attaining equality (Wulff equilibrium shape!) IFF h / L == g_top / g_side!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    g_top, g_side = Fraction(3), Fraction(2)
    V = Fraction(24)  # Wulff shape: h/L = 3/2 -> L=2, h=3 -> V = 4*3 = 12? Try L=2, h=3 => V=12!
    V = Fraction(12)
    def Esurf(L):
        h = V / (L * L)
        return 2 * L * L * g_top + 4 * L * h * g_side
    E_wulff = Esurf(Fraction(2))  # h=3, h/L = 3/2 == g_top/g_side -> E = 24 + 48 = 72!
    assert (E_wulff / 3) ** 3 == 8 * V * V * g_top * (g_side ** 2)
    for L in (Fraction(1), Fraction(3, 2), Fraction(3), Fraction(4)):
        assert Esurf(L) > E_wulff
    checks.append("cspbbr3_wulff_surf:amgm_wulff_min=4/4,exact_eq=1/1")
    payload = "|".join(checks)
    print("CSPBBR3_WULFF_SURF:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
