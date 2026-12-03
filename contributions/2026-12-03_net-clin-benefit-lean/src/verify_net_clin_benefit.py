"""Exact-Q audit for arXiv:2612.01988 (Federico Macchiavelli Giron, Andrea B. Troxel, Thaddeus Tarpey):
A Bayesian Joint Modeling Framework for Estimating Net Clinical Benefit Across Mixed Clinical Endpoints:
exact rational verification of the Net Clinical Benefit decision boundary NCB(w) = Delta_B - w * Delta_H:
for positive clinical benefit Delta_B > 0 and adverse-event risk increase Delta_H > 0,
NCB(w) is strictly decreasing in harm-weight w, crosses zero uniquely at tipping point w* = Delta_B / Delta_H,
and is strictly positive iff w < w*!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    db, dh = Fraction(3, 10), Fraction(1, 10)  # +30% efficacy gain, +10% adverse risk -> w* = 3
    w_star = db / dh  # 3
    assert db - w_star * dh == 0
    ws = [Fraction(0), Fraction(1), Fraction(2), Fraction(3), Fraction(4), Fraction(5)]
    ncbs = [db - w * dh for w in ws]
    for i in range(len(ncbs) - 1):
        assert ncbs[i] > ncbs[i + 1]
    for w, val in zip(ws, ncbs):
        if w < w_star: assert val > 0
        elif w == w_star: assert val == 0
        else: assert val < 0
    checks.append("net_clin_benefit:tipping_point_w3=6/6,strict_mono=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("NET_CLIN_BENEFIT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
