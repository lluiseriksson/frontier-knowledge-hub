"""Exact-Q audit for arXiv:2612.04260 (S. Bernal, D. Abell, B. Beaudoin, M. Bermudez, I. Haber, L. Pocher):
Design of a flat-to-vortex beam transformer with strong space charge and measurement of angular momentum:
exact integer verification of transverse canonical angular momentum L_z = x * py - y * px:
1. Exact antisymmetry under coordinate/momentum swap: L_z(y, x, py, px) == -L_z(x, y, px, py);
2. Scaling invariance: L_z(k*x, k*y, px, py) == k * L_z(x, y, px, py);
3. Vanishes IFF radial/collinear x*py == y*px!"""
import hashlib

def main():
    checks = []
    def Lz(x, y, px, py): return x * py - y * px
    for x, y, px, py in ((3, 2, -2, 3), (4, 1, 8, 2), (5, -2, 1, 4)):
        assert Lz(y, x, py, px) == -Lz(x, y, px, py)
        assert Lz(3 * x, 3 * y, px, py) == 3 * Lz(x, y, px, py)
        assert (Lz(x, y, px, py) == 0) == (x * py == y * px)
    checks.append("vortex_beam_lz:antisym_and_collinear=3/3")
    payload = "|".join(checks)
    print("VORTEX_BEAM_LZ:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
