"""Exact-Q verifier for Morris-Shin quadratic coordination game best-response & equilibrium optimality (arXiv:2612.03633)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Morris-Shin coordination loss L_i(a_i, a_j; theta) = (1 - r)*(a_i - theta)^2 + r*(a_i - a_j)^2
    # Unique best response a_i* = (1 - r)*theta + r*a_j achieves exact minimum r*(1 - r)*(theta - a_j)^2!
    r = Fraction(3, 5)
    theta = Fraction(4)
    aj = Fraction(9)
    br = (1 - r) * theta + r * aj  # 2/5*4 + 3/5*9 = 35/5 = 7
    loss = lambda a: (1 - r) * ((a - theta) ** 2) + r * ((a - aj) ** 2)
    min_loss = r * (1 - r) * ((theta - aj) ** 2)  # 6/25 * 25 = 6
    br_ok = (br == Fraction(7) and loss(br) == min_loss == Fraction(6) and
             all(loss(a) - loss(br) == (a - br) ** 2 for a in [Fraction(4), Fraction(6), Fraction(7), Fraction(8), Fraction(10)]))
    ok &= br_ok
    lines.append(f"morris_shin_best_response: br={br} min_loss={min_loss} exact_quadratic_gap={br_ok}")

    # 2. Unique complete-information Nash equilibrium: a1 = (1-r1)*theta + r1*a2, a2 = (1-r2)*theta + r2*a1
    # For any heterogeneous strategic complementarities r1, r2 in [0, 1): unique solution is a1 = a2 = theta!
    r1, r2 = Fraction(2, 5), Fraction(3, 4)
    # Determinant of I - [[0, r1], [r2, 0]] is 1 - r1*r2 = 1 - 3/10 = 7/10 > 0
    det_br = 1 - r1 * r2
    eq_ok = (det_br == Fraction(7, 10) > 0 and
             (1 - r1) * theta + r1 * theta == theta and
             (1 - r2) * theta + r2 * theta == theta)
    ok &= eq_ok
    lines.append(f"heterogeneous_coordination_unique_nash: det={det_br}>0 consensus_at_theta={eq_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
