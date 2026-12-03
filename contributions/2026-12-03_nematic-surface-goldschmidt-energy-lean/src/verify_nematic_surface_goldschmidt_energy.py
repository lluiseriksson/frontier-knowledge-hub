"""Exact-Q verifier for coaxial-ring Goldschmidt area threshold h/R=1/2 & Oseen-Frank nematic energy (arXiv:2612.04134)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Coaxial-ring surface energy: cylinder area / pi = 4*R*h vs two flat Goldschmidt disks / pi = 2*R^2
    # Difference / pi = 2*R*(2*h - R): cylinder strictly beats disks iff h/R < 1/2, equal at h/R = 1/2!
    R = Fraction(4)
    gold_ok = True
    for h, expect_sign in [(Fraction(1), -1), (Fraction(3, 2), -1), (Fraction(2), 0), (Fraction(5, 2), 1), (Fraction(3), 1)]:
        diff = 4 * R * h - 2 * R * R
        sign = -1 if diff < 0 else (1 if diff > 0 else 0)
        if diff != 2 * R * (2 * h - R) or sign != expect_sign:
            gold_ok = False
    ok &= gold_ok
    lines.append(f"goldschmidt_cylinder_vs_disks_threshold_h_R_half={gold_ok}")

    # 2. Oseen-Frank nematic elastic energy E_OF = (1/2) * (K1*s^2 + K2*t^2 + K3*b^2) >= 0
    # Strict positivity on distorted nematic fields, exact zero on uniform aligned director (s=t=b=0)
    K1, K2, K3 = Fraction(3, 2), Fraction(1), Fraction(5, 2)
    e_unif = (K1 * 0 + K2 * 0 + K3 * 0) / 2
    e_dist = (K1 * Fraction(1, 3) ** 2 + K2 * Fraction(-1, 2) ** 2 + K3 * Fraction(2, 5) ** 2) / 2
    of_ok = (e_unif == 0 and e_dist == Fraction(49, 120) and e_dist > 0)
    ok &= of_ok
    lines.append(f"oseen_frank_nematic_energy: uniform={e_unif} distorted={e_dist} ok={of_ok}")

    # 3. Rational Taylor lower-bound bracket for catenoid profile cosh(x) >= 1 + x^2/2 + x^4/24
    # At x = 1: 1 + 1/2 + 1/24 = 37/24 (compare exact cosh(1) ~ 1.54308, 37/24 = 1.54167 < cosh(1))
    # Catenoid waist ratio at x = 6/5: h/R = x / cosh(x) ~ 0.6627 > 1/2 (cylinder threshold)
    c_approx = Fraction(1) + Fraction(6, 5) ** 2 / 2 + Fraction(6, 5) ** 4 / 24
    ratio_approx = Fraction(6, 5) / c_approx
    cat_ok = (c_approx == Fraction(1129, 625) and Fraction(1, 2) < ratio_approx < Fraction(2, 3))
    ok &= cat_ok
    lines.append(f"catenoid_profile_taylor_bracket: cosh_4(6/5)={c_approx} h/R_approx={ratio_approx} in_(1/2,2/3)={cat_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
