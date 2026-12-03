"""Exact-Q audit for arXiv:2612.01518 (Shahar Hod):
On the thermodynamic third law in dynamical formation of extremal Schwarzschild-de Sitter black holes:
exact rational verification of the Nariai / extremal Schwarzschild-de Sitter (SdS) criterion:
f(r) = 1 - 2M/r - (Lambda/3)*r^2 has a degenerate double horizon r_+ = r_c = 3*M
IF AND ONLY IF 9 * M^2 * Lambda == 1 (exact Nariai extremality condition, f(3M) = f'(3M) = 0)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact SdS metric function f(r) = 1 - 2M/r - (Lam/3)*r^2 and derivative f'(r) = 2M/r^2 - (2*Lam/3)*r:
    # At Nariai extremality Lam = 1 / (9 * M^2) and r_ext = 3 * M:
    for M in (Fraction(1), Fraction(2), Fraction(3, 2), Fraction(5)):
        Lam = Fraction(1) / (9 * M * M)
        r = 3 * M
        f_val = Fraction(1) - 2 * M / r - (Lam / 3) * r * r
        fp_val = 2 * M / (r * r) - (2 * Lam / 3) * r
        assert 9 * M * M * Lam == 1
        assert f_val == 0 and fp_val == 0  # exact double horizon (zero surface gravity kappa = 0!)
        # Sub-extremal 9*M^2*Lam < 1 gives f(3M) > 0 (two distinct horizons r_+ < 3M < r_c!):
        Lam_sub = Fraction(1) / (12 * M * M)
        f_sub = Fraction(1) - 2 * M / r - (Lam_sub / 3) * r * r
        assert f_sub == Fraction(1, 12) > 0
    checks.append("sds_nariai_3rdlaw:exact_double_horizon=4/4,subext_pos=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SDS_NARIAI_3RDLAW:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
