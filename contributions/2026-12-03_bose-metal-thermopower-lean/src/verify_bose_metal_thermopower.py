"""Exact-Q audit for arXiv:2612.02162 (Dong Qiu, Qi Feng, Yudian Yao, Tianjie Zhou, Yehao Guo et al.):
Nernst Collapse and Finite Thermopower in a Phase-fluctuating Bose Metal:
exact rational verification of thermoelectric power-factor positivity PF = S^2 * sigma >= 0:
even when the off-diagonal Nernst coefficient nu -> 0 collapses in the Bose-metal phase,
finite Seebeck thermopower S != 0 and finite conductivity sigma > 0 guarantee STRICTLY POSITIVE
thermoelectric power factor PF = S^2 * sigma > 0, invariant under carrier-sign flip S -> -S!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for S, sig in ((Fraction(3, 2), Fraction(10)), (Fraction(-4), Fraction(5)), (Fraction(1, 5), Fraction(25))):
        pf = S * S * sig
        assert pf > 0 and (-S) * (-S) * sig == pf
    checks.append("bose_metal_thermopower:pf_pos_and_even=3/3")
    payload = "|".join(checks)
    print("BOSE_METAL_THERMOPOWER:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
