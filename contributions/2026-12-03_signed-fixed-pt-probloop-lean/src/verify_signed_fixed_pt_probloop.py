"""Exact-Q audit for arXiv:2612.02006 (Mingqi Yang, Bohan Ma, Jianwei Yin, Mingshuai Chen):
Exact Inference Without Positivity: Certifying Signed Fixed Points for Probabilistic Loops:
exact rational verification of a geometric-loop exit-state fixed point F(z) = p / (1 - (1-p)*z)
whose reduced denominator is zero-free on the closed unit disc |z| <= 1 and yields exact sum 1."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Geometric loop: exit with prob p = 1/3, continue with prob q = 2/3:
    # Occupation generating function G(z) = p / (1 - q*z); denominator 1 - q*z has root z = 1/q = 3/2 > 1!
    p = Fraction(1, 3)
    q = 1 - p
    root = Fraction(1, q)
    assert root == Fraction(3, 2) > 1  # zero-free on closed unit disc |z| <= 1 -> finite total variation!
    # Exact exit posterior mass G(1) == p / (1 - q) == 1:
    G1 = p / (1 - q)
    assert G1 == Fraction(1)
    # Fixed-point equation G(z) == p + q * z * G(z) at z = -1, 0, 1/2, 1:
    for z in (Fraction(-1), Fraction(0), Fraction(1, 2), Fraction(1)):
        Gz = p / (1 - q * z)
        assert Gz == p + q * z * Gz
    checks.append(f"signed_fixed_pt_prob_loop:root={root}>1,G1={G1},fp_eq=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SIGNED_FIXED_PT_PROBLOOP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
