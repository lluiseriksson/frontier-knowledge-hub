"""Exact-Q audit for arXiv:2612.03396 (Yushen Lin):
Data-heterogeneity-aware pinching-antenna federated learning:
unbiased inverse-probability-weighted (IPW) FedAvg, exact outage-odds variance
factor (1 - p)/p, and monotone convergence error reduction."""
from fractions import Fraction
import hashlib

def ipw_stats(p: Fraction, g: Fraction):
    # With prob p: estimate g / p; with prob 1 - p: estimate 0
    mean = p * (g / p) + (1 - p) * Fraction(0)
    var = p * (g / p - g)**2 + (1 - p) * (0 - g)**2
    outage_odds = (1 - p) / p
    assert mean == g
    assert var == outage_odds * g**2
    return mean, var, outage_odds

def main():
    checks = []
    # Device 1 (high heterogeneity weight g1 = 3): p increases 1/2 -> 3/4 via pinching antenna
    m1a, v1a, o1a = ipw_stats(Fraction(1, 2), Fraction(3))
    m1b, v1b, o1b = ipw_stats(Fraction(3, 4), Fraction(3))
    assert o1a == 1 and o1b == Fraction(1, 3)
    assert v1a == 9 and v1b == 3 and v1b < v1a
    checks.append(f"dev1_var:{v1a}->{v1b},odds:{o1a}->{o1b}")

    # 2-device weighted convergence error sum_k w_k * (1 - p_k)/p_k
    w1, w2 = Fraction(5), Fraction(2)
    err_before = w1 * Fraction(1, 1) + w2 * Fraction(1, 2)  # p1=1/2, p2=2/3 -> 5 + 1 = 6
    err_after = w1 * Fraction(1, 3) + w2 * Fraction(1, 2)   # p1=3/4, p2=2/3 -> 5/3 + 1 = 8/3
    assert err_before == 6 and err_after == Fraction(8, 3) < err_before
    checks.append(f"fl_error:{err_before}->{err_after}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PINCHING_ANTENNA_FL_OUTAGE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
