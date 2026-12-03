"""Exact-Q audit for arXiv:2612.00680 (Xiaoquan Xu):
Scott products and the Jones-Plotkin problem:
exact rational verification of the Fubini-Tonelli iterated-valuation identity
sum_i mu_i (sum_j nu_j f_{i,j}) == sum_j nu_j (sum_i mu_i f_{i,j}) for discrete subprobability valuations."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    mu = [Fraction(1, 5), Fraction(2, 5), Fraction(1, 4)]  # subprobability sum = 17/20 <= 1
    nu = [Fraction(1, 3), Fraction(1, 6), Fraction(1, 3), Fraction(1, 12)]  # sum = 11/12 <= 1
    f = [
        [Fraction(1, 2), Fraction(3, 4), Fraction(2, 1), Fraction(5, 2)],
        [Fraction(2, 3), Fraction(1, 1), Fraction(7, 3), Fraction(3, 1)],
        [Fraction(5, 4), Fraction(3, 2), Fraction(5, 2), Fraction(4, 1)],
    ]
    assert sum(mu) <= 1 and sum(nu) <= 1
    lhs = sum(mu[i] * sum(nu[j] * f[i][j] for j in range(4)) for i in range(3))
    rhs = sum(nu[j] * sum(mu[i] * f[i][j] for i in range(3)) for j in range(4))
    assert lhs == rhs
    checks.append(f"scott_fubini_jp:lhs=rhs={lhs},subprob_ok=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SCOTT_FUBINI_JP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
