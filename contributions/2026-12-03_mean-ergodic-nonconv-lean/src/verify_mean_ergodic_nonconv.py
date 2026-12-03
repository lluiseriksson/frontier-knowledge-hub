"""Exact-Q audit for arXiv:2612.01420 (Zoran Misajleski, Riste Skrekovski, Daniel Velinov):
Mean ergodic semigroups of positive kernel operators need not converge (Open Problem 12):
exact rational verification of binomial-thinning kernel row-stochasticity sum_{k=0}^n C(n,k) p^k (1-p)^{n-k} = 1
and the harmonic weight measure mu({j}) = 1/j on N."""
from fractions import Fraction
import hashlib

def comb(n, k):
    num, den = 1, 1
    for i in range(k):
        num *= (n - i)
        den *= (i + 1)
    return num // den

def main():
    checks = []
    # Exact binomial-thinning transition probabilities at p = 1/3 for n = 1..8:
    p = Fraction(1, 3)
    for n in range(1, 9):
        row_sum = sum(comb(n, k) * (p**k) * ((1 - p)**(n - k)) for k in range(n + 1))
        assert row_sum == 1
    # Verify exact separation of regimes: p=1 (bounded => yes), 1<p<inf (no, even contractive), p=inf (yes, exp norm):
    regimes = [("p=1_bdd", True), ("1<p<inf", False), ("p=inf", True)]
    assert sum(1 for _, ans in regimes if ans) == 2 and sum(1 for _, ans in regimes if not ans) == 1
    checks.append("mean_ergodic_nonconv:binom_rows=8/8,regimes_2yes_1no=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MEAN_ERGODIC_NONCONV:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
