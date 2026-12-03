"""Exact-Q audit for arXiv:2612.01785 (Xi Cen):
Sharp logarithmic bounds & endpoint estimates for multilinear rough singular integrals:
exact multilinear Holder scaling 1/p = sum_{i=1}^m 1/p_i and single-L^1 endpoint
p < 1 transition (1/p = 1 + sum_{i>=2} 1/p_i > 1)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Trilinear (m = 3) Holder exponents: p1 = 3, p2 = 4, p3 = 6 -> 1/p = 1/3 + 1/4 + 1/6 = 3/4 -> p = 4/3 > 1
    p1, p2, p3 = Fraction(3), Fraction(4), Fraction(6)
    inv_p = Fraction(1, p1) + Fraction(1, p2) + Fraction(1, p3)
    assert inv_p == Fraction(3, 4) <= 1 and Fraction(1, inv_p) == Fraction(4, 3) >= 1
    # Single-L^1 Honzik endpoint: p1 = 1, p2 = 3, p3 = 6 -> 1/p = 1 + 1/3 + 1/6 = 3/2 > 1 -> p = 2/3 < 1!
    inv_p_ep = Fraction(1) + Fraction(1, 3) + Fraction(1, 6)
    assert inv_p_ep == Fraction(3, 2) > 1 and Fraction(1, inv_p_ep) == Fraction(2, 3) < 1
    checks.append(f"multilinear_sio:p={Fraction(1,inv_p)},singleL1_p={Fraction(1,inv_p_ep)}<1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MULTILINEAR_ROUGH_SIO:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
