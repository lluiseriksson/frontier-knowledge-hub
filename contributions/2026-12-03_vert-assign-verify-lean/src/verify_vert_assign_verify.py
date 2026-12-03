"""Exact-Q audit for arXiv:2612.01204 (Gaoji Hu, Yingkai Li):
Vertical Assignment with Costly Verification:
exact rational verification of lottery/mean-preserving allocation convexity in vertical assignment:
allocating a high-quality item (q_H) and low-quality item (q_L < q_H) via a lottery with prob p in (0, 1)
achieves expected quality q_bar(p) = p*q_H + (1 - p)*q_L strictly inside (q_L, q_H), while preserving
exact total quality supply q_bar(p) + q_bar(1 - p) == q_H + q_L identically!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    qH, qL = Fraction(9), Fraction(3)
    for p in (Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)):
        q1 = p * qH + (1 - p) * qL
        q2 = (1 - p) * qH + p * qL
        assert qL < q1 < qH and qL < q2 < qH
        assert q1 + q2 == qH + qL == Fraction(12)
    checks.append("vert_assign_verify:lottery_supply_cons=4/4,strict_interior=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("VERT_ASSIGN_VERIFY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
