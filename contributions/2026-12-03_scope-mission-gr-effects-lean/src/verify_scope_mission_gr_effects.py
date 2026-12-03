"""Exact-Q audit for arXiv:2612.03771 (Chao Shen, Jun Lin, Muhammad Zahid):
General relativistic effects in the SCOPE solar-proximity mission:
perihelion vs aphelion gravitational redshift, 1PN total frequency shift,
and exact inverse-square acceleration amplification."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # SCOPE perihelion r_p = 4.95 R_sun = 99/20 R_sun; compare against r_a = 100 R_sun
    r_p = Fraction(99, 20)
    r_a = Fraction(100, 1)
    # Dimensionless solar potential at 1 R_sun: GM/(c^2 R_sun) ~ 212 / 10^8
    phi_sun = Fraction(212, 10**8)
    z_p = phi_sun / r_p
    z_a = phi_sun / r_a
    ratio_z = z_p / z_a
    assert ratio_z == Fraction(2000, 99) > 20
    # Acceleration ratio (r_a / r_p)^2 = (2000/99)^2 = 4000000 / 9801 > 408
    ratio_g = (r_a / r_p) ** 2
    assert ratio_g == Fraction(4000000, 9801) > 408
    checks.append(f"redshift_ratio={ratio_z},accel_ratio={ratio_g}")

    # 1PN frequency shift: df/f = -(Phi + v^2/2)/c^2
    # v_p = 271 km/s, c = 300000 km/s -> v_p/c = 271/300000
    beta_p = Fraction(271, 300000)
    beta_a = Fraction(30, 300000)
    shift_p = z_p + beta_p**2 / 2
    shift_a = z_a + beta_a**2 / 2
    assert shift_p > shift_a > 0
    checks.append(f"1pn_shift_ratio_gt_20={shift_p > 20 * shift_a}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SCOPE_MISSION_GR_EFFECTS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
