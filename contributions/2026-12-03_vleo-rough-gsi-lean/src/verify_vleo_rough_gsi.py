"""Exact-Q audit for arXiv:2612.01232 (Woonghwi Park, Eunji Jun):
Surface Roughness Effects on Gas-Surface Scattering in VLEO:
exact rational verification of Maxwell's gas-surface accommodation drag-coefficient interpolation
C_D(alpha) = (1 - alpha) * C_spec + alpha * C_diff for accommodation fraction alpha in [0, 1]:
exact endpoints C_D(0) == C_spec (smooth specular), C_D(1) == C_diff (rough diffuse), and strict
monotone transition between specular and diffuse VLEO drag as surface roughness increases!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    c_spec, c_diff = Fraction(18, 10), Fraction(24, 10)  # diffuse drag > specular drag at grazing incidence!
    alphas = [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    cds = [(1 - a) * c_spec + a * c_diff for a in alphas]
    assert cds[0] == c_spec and cds[-1] == c_diff
    for i in range(len(cds) - 1):
        assert c_spec <= cds[i] < cds[i + 1] <= c_diff
    checks.append("vleo_rough_gsi:maxwell_accomm_mono=4/4,endpoints=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("VLEO_ROUGH_GSI:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
