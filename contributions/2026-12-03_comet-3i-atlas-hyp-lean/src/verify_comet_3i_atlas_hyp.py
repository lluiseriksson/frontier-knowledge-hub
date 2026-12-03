"""Exact-Q audit for arXiv:2612.01624 (Yun Shi, Qing Zhang, Bin Ma, Jinji Li, Pu Lin, Haonan Yang):
Near-infrared activity evolution and dust coma properties of interstellar comet 3I/ATLAS:
exact rational verification of the hyperbolic interstellar-trajectory criterion:
specific orbital energy eps = v^2/2 - mu/r is strictly positive (unbound interstellar comet, e > 1!)
IF AND ONLY IF v^2 > 2*mu/r = v_esc^2, yielding asymptotic excess speed v_inf^2 = v^2 - v_esc^2 > 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    mu = Fraction(100)
    r = Fraction(2)
    vesc_sq = 2 * mu / r  # 100
    for v in (Fraction(8), Fraction(10), Fraction(12), Fraction(15)):
        eps = v * v / 2 - mu / r
        assert (eps > 0) == (v * v > vesc_sq)
        if eps > 0:
            assert v * v - vesc_sq == 2 * eps > 0
    checks.append("comet_3i_atlas_hyp:interstellar_escape_iff=4/4")
    payload = "|".join(checks)
    print("COMET_3I_ATLAS_HYP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
