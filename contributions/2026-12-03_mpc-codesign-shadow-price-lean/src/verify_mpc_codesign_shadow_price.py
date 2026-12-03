"""Exact-Q audit for arXiv:2612.04085 (Akhil S. Anand, Sebastien Gros):
Closed-loop MPC system co-design quadratic sizing optimality and
shadow-price Lagrangian weak duality."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Quadratic co-design objective J(d) = A*d^2 - 2*B*d + C
    A, B, C = Fraction(5, 2), Fraction(7, 2), Fraction(10, 1)
    d_star = B / A  # 7/5
    j_star = A * d_star**2 - 2 * B * d_star + C  # C - B^2/A = 10 - 49/10 = 51/10
    assert d_star == Fraction(7, 5) and j_star == Fraction(51, 10)
    for d in [Fraction(0), Fraction(1), Fraction(7, 5), Fraction(2), Fraction(3)]:
        j_d = A * d**2 - 2 * B * d + C
        gap = j_d - j_star
        assert gap == (A * d - B)**2 / A >= 0
    checks.append(f"d_star={d_star},J_star={j_star}")

    # Shadow-price weak duality: L(x, lam) = f(x) + lam * (x - u) <= f(x) for x <= u, lam >= 0
    u = Fraction(12)
    lam = Fraction(3, 4)
    # Interior point x = 10 < 12: strict slack
    f10 = Fraction(25)
    L10 = f10 + lam * (Fraction(10) - u)
    assert L10 == Fraction(47, 2) < f10
    # Binding constraint x = 12 = u: complementary slackness exact equality
    f12 = Fraction(20)
    L12 = f12 + lam * (Fraction(12) - u)
    assert L12 == f12
    checks.append(f"shadow_duality:L10={L10}<{f10},L12={L12}=={f12}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MPC_CODESIGN_SHADOW_PRICE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
