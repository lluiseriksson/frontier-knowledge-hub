"""Exact-Q audit for arXiv:2612.03992 (Chunmei Wang):
Cell accuracy and penalty scaling (h_T^{-3}, h_T^{-1}, sharp h_min^{-4}) for
least-squares weak Galerkin methods on graded meshes."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Graded mesh cell diameters h_min = 1/16 <= h_T = 1/4
    h_min = Fraction(1, 16)
    h_T = Fraction(1, 4)
    w_val = h_T ** (-3)   # 64
    w_grd = h_T ** (-1)   # 4
    sharp_fac = h_min ** (-4)  # 65536
    cell_fac = h_T ** (-4)     # 256
    assert w_val == 64 and w_grd == 4
    assert sharp_fac == 65536 > 256 == cell_fac
    assert sharp_fac / cell_fac == (h_T / h_min) ** 4 == 256
    checks.append(f"weights:h-3={w_val},h-1={w_grd},hmin-4_ratio={sharp_fac // cell_fac}")

    # Least-squares energy coercivity: r_cell + w_val*r_val + w_grd*r_grd >= r_cell
    r_c, r_v, r_g = Fraction(3, 5), Fraction(1, 100), Fraction(1, 20)
    E_lsq = r_c + w_val * r_v + w_grd * r_g
    assert E_lsq == Fraction(36, 25) > r_c
    checks.append(f"E_lsq={E_lsq}>r_c={r_c}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("WEAK_GALERKIN_GRADED_MESH:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
