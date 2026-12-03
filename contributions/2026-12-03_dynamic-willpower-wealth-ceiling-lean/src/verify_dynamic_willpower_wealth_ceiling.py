"""Exact-Q audit for arXiv:2612.03717 (Simon Grant, Meng-Yu Liang, Marie-Louise Viero):
Dynamic willpower stock, temptation exposure cost vs commitment, and stationary
liquid-wealth ceiling."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Same chosen action utility u = 10; external enforcement leaves temptation tau = 3
    # and depletes willpower by delta = 2; temptation removal avoids tau and strengthens by +1
    u = Fraction(10)
    tau = Fraction(3)
    w0 = Fraction(8)
    u_enforced = u - tau
    u_removed = u
    w_enforced = w0 - Fraction(2)
    w_removed = w0 + Fraction(1)
    assert u_removed - u_enforced == tau > 0
    assert w_removed - w_enforced == 3 > 0
    checks.append(f"autonomy_gap:du={u_removed - u_enforced},dw={w_removed - w_enforced}")

    # Stationary saving wealth ceiling:
    # Resistance cost alpha * W <= beta * w_bar -> W_max = (beta / alpha) * w_bar
    alpha = Fraction(2, 5)
    beta = Fraction(3, 2)
    w_bar = Fraction(12)
    w_max = (beta * w_bar) / alpha
    assert w_max == Fraction(45)
    # Sustainable wealth W = 40 <= 45 succeeds; W = 50 > 45 exceeds willpower capacity
    assert alpha * 40 <= beta * w_bar
    assert alpha * 50 > beta * w_bar
    checks.append(f"wealth_ceiling:W_max={w_max},deficit_50={alpha*50 - beta*w_bar}")

    # Multi-period stationary willpower contraction: w_{t+1} = (1-lam)*w_t + lam*w_bar
    lam = Fraction(1, 4)
    w = Fraction(4)
    for _ in range(3):
        w = (1 - lam) * w + lam * w_bar
    # w_3 = 12 - 8*(3/4)^3 = 12 - 27/8 = 69/8
    assert w == Fraction(69, 8)
    checks.append(f"w_after_3={w}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DYNAMIC_WILLPOWER_CEILING:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
