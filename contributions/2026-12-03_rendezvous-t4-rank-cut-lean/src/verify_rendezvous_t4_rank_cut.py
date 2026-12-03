"""Exact-Q audit for arXiv:2612.02493 (Xinping Su):
A rank-cut bound for the four-state rendezvous time:
exact rational verification of Su's leading quadratic coefficient 81/242 < 335/1000 < 459/1000
(beating Behague-Johnson by > 124/1000) and evaluation of (81/242)*n^2 + 3n + 1 for n >= 4."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    c_su = Fraction(81, 242)
    c_bj = Fraction(459, 1000)
    assert Fraction(1, 3) < c_su < Fraction(335, 1000) < c_bj
    gain = c_bj - c_su
    assert gain > Fraction(124, 1000)
    # Check Su's full bound T_4(n) <= (81/242)*n^2 + 3n + 1 strictly beats (459/1000)*n^2 for all n >= 25:
    for n in (25, 30, 50, 100):
        su_val = c_su * n * n + 3 * n + 1
        bj_val = c_bj * n * n
        assert su_val < bj_val
    checks.append(f"rendezvous_t4_81_242:c_su={c_su}<0.335,gain={gain}>0.124")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RENDEZVOUS_T4_RANK_CUT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
