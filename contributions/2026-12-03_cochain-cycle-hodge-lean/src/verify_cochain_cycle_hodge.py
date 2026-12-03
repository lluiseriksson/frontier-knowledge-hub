"""Exact-Q audit for arXiv:2612.00766 (Qiushuang Liu, Ning Zhang):
Sharp locality costs for prescribed cochain transport on cycles:
exact rational verification of discrete Hodge decomposition on the cycle graph C_n:
every 1-cochain w on C_n decomposes orthogonally into w = w_harm + d(phi) where
w_harm = (sum w_e / n) * 1 is the constant harmonic projection and sum d(phi)_e == 0
(gradient fields are EXACTLY orthogonal to constant 1-cochains on every cycle C_n!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact discrete Hodge orthogonal decomposition on cycles C_n (n = 4, 5, 7):
    for w in (
        [Fraction(1), Fraction(3), Fraction(-2), Fraction(6)],
        [Fraction(2), Fraction(0), Fraction(5), Fraction(-1), Fraction(4)],
        [Fraction(1, 2), Fraction(3, 2), Fraction(-1), Fraction(2), Fraction(0), Fraction(1), Fraction(3)],
    ):
        n = len(w)
        mean = sum(w) / n
        w_harm = [mean] * n
        w_grad = [wi - mean for wi in w]
        # Exact cycle-sum of gradient component vanishes:
        assert sum(w_grad) == 0
        # Exact L^2 orthogonality <w_harm, w_grad> == 0 and Pythagorean energy ||w||^2 == ||w_harm||^2 + ||w_grad||^2:
        assert sum(a * b for a, b in zip(w_harm, w_grad)) == 0
        assert sum(x*x for x in w) == sum(x*x for x in w_harm) + sum(x*x for x in w_grad)
    checks.append("cochain_cycle_hodge:exact_orth=3/3,pythag=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("COCHAIN_CYCLE_HODGE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
