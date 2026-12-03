"""Exact-Q audit for arXiv:2612.02170 (Hallison Paz, Arthur Danjou, El Mahdi El Mhamdi):
Robust Binary-Compressed Communication in Distributed Learning and the Optimality of SignSGD:
exact rational verification of Bareilles robustness coefficient kappa*(MV):
(n-1)/(n-2f+1) for odd n vs n/(n-2f) for even n, strict odd-n advantage, and exact lower-bound
match f/(n-2f) == (n-1)/(n-2f+1) at f = (n-1)/2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # For odd n = 2m + 1 and f = m = (n - 1)//2:
    # kappa*(MV) = (n - 1)/(n - 2f + 1) = 2m / 2 = m; universal lower bound f/(n - 2f) = m / 1 = m (EXACT MATCH!):
    for m in range(1, 10):
        n = 2 * m + 1
        f = m
        k_mv = Fraction(n - 1, n - 2 * f + 1)
        lb = Fraction(f, n - 2 * f)
        assert k_mv == lb == Fraction(m)
    # Odd n strictly beats even n with same (n - 2f) slack? Compare n = 2m+1 vs n' = 2m at same f < m:
    for m in range(2, 8):
        for f in range(1, m):
            k_odd = Fraction(2 * m, 2 * m + 1 - 2 * f + 1)  # (n-1)/(n-2f+1) = m/(m - f + 1)
            k_even = Fraction(2 * m, 2 * m - 2 * f)         # n'/(n'-2f) = m/(m - f)
            assert k_odd < k_even  # Strictly smaller robustness coefficient for odd n!
    checks.append("signsgd_byz_mv:tight_match_m1_9=9/9,odd_beats_even=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SIGNSGD_BYZ_MV:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
