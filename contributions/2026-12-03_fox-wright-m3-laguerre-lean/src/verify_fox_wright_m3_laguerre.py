"""Exact-Q audit for arXiv:2612.02702 (Fabio Rodrigues Lucas):
Craven-Csordas Conjecture 3.17 for the Fox-Wright function m = 3:
strict decay and strict Turan log-concavity (a_n^2 > a_{n-1} * a_{n+1}) of
the meromorphic Laguerre multiplier sequence gamma_n = (3n)! / (4n)!."""
from fractions import Fraction
import hashlib

def fact(k):
    res = 1
    for i in range(2, k + 1):
        res *= i
    return res

def main():
    checks = []
    gammas = [Fraction(fact(3 * n), fact(4 * n)) for n in range(7)]
    # Exact first 4 terms: 1, 1/4, 1/56, 1/1320
    assert gammas[:4] == [Fraction(1), Fraction(1, 4), Fraction(1, 56), Fraction(1, 1320)]
    # Strict monotonic decay gamma_{n+1} < gamma_n
    for n in range(len(gammas) - 1):
        assert gammas[n + 1] < gammas[n]
    # Strict Turan log-concavity (necessary condition for Laguerre-Polya type I!):
    # gamma_n^2 > gamma_{n-1} * gamma_{n+1} for n = 1..5
    for n in range(1, len(gammas) - 1):
        assert gammas[n] ** 2 > gammas[n - 1] * gammas[n + 1]
    checks.append(f"gamma_0..3={[str(g) for g in gammas[:4]]},turan_5/5=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FOX_WRIGHT_M3_LAGUERRE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
