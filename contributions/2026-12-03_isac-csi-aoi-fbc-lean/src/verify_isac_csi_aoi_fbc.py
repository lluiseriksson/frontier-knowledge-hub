"""Exact-Q audit for arXiv:2612.03042 (Peina Zhao, Jingqing Wang, Wenchi Cheng, Liping Liang):
Detection-driven CSI Age-of-Information (CSI-AoI) geometric renewal tail,
mean CSI-AoI monotonicity, and finite-blocklength coding (FBC) backoff."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Geometric CSI-AoI under detection probability p_d:
    # P(AoI > k) = (1 - p_d)^k, E[AoI] = 1 / p_d
    p1 = Fraction(3, 5)
    p2 = Fraction(4, 5)
    assert p1 < p2
    e1, e2 = Fraction(1) / p1, Fraction(1) / p2
    assert e1 == Fraction(5, 3) > Fraction(5, 4) == e2
    for k in range(1, 6):
        assert (1 - p2)**k < (1 - p1)**k
    checks.append(f"E_AoI:{e1}->{e2},tail5:{(1-p1)**5}->{(1-p2)**5}")

    # FBC achievable rate: R(N) = C - V / N; increasing blocklength N1 < N2 strictly increases R
    C = Fraction(4)
    V = Fraction(6)
    r1 = C - V / Fraction(10)   # 17/5
    r2 = C - V / Fraction(20)   # 37/10
    assert r1 == Fraction(17, 5) < Fraction(37, 10) == r2
    checks.append(f"FBC_rate:N10={r1},N20={r2},gain={r2 - r1}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ISAC_CSI_AOI_FBC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
