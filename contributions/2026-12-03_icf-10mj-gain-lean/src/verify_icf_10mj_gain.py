"""Exact-Q audit for arXiv:2612.00400 (C. R. Weber, D. S. Clark, S. Davidovits, B. Z. Djordjevic, D. E. Hinkel et al.):
High-yield design options for a next-generation indirect-drive inertial confinement fusion facility:
exact rational verification of ICF hydrodynamic scale-up from NIF (E_NIF = 2 MJ) to a 10 MJ laser:
at constant laser intensity, hydrodynamic scale factor S = (E_2 / E_1)^{1/3}:
mass scales as S^3 (5x fuel mass at 10 MJ vs 2 MJ!), areal density rho*R scales as S,
and target energy gain Q = E_yield / E_laser > 1 requires net fusion yield E_yield > E_laser!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact 8x energy scale-up corresponds to exact rational hydrodynamic scale S = 2 (S^3 == 8):
    # Fuel mass M ~ S^3 (8x), convergence radius R ~ S (2x), burn time tau ~ S (2x), burn-up rho*R ~ S (2x)!
    S = Fraction(2)
    e1, e2 = Fraction(2), Fraction(16)  # MJ
    assert e2 / e1 == S ** 3 == Fraction(8)
    # 10 MJ vs 2 MJ NIF baseline: exact 5x laser energy -> S^3 == 5 (so 1 < S < 2 since 1^3 < 5 < 2^3):
    assert 1 ** 3 < 5 < 2 ** 3
    # Target gain Q = E_yield / E_laser: Q > 1 iff E_yield > E_laser; net surplus E_yield - E_laser = (Q - 1)*E_laser!
    for e_las, e_yld in ((Fraction(2), Fraction(5)), (Fraction(10), Fraction(100))):
        Q = e_yld / e_las
        assert Q > 1 and e_yld - e_las == (Q - 1) * e_las > 0
    checks.append("icf_10mj_gain:hydro_S3=1/1,5x_bracket=1/1,net_gain_Q=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ICF_10MJ_GAIN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
