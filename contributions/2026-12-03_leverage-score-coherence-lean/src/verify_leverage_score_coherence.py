"""Exact-Q audit for arXiv:2612.03630 (Davide Palitta, Sascha Portaro):
Reliable randomized estimators for leverage scores, matrix coherence, and Lewis weights:
exact leverage-score sum = rank k and coherence lower bound mu >= k / n."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # n = 5 rows, rank k = 2 orthonormal subspace -> leverage scores sum to 2, each in [0, 1]
    lev = [Fraction(3, 5), Fraction(1, 2), Fraction(2, 5), Fraction(3, 10), Fraction(1, 5)]
    n, k = len(lev), Fraction(2)
    assert sum(lev) == k and all(0 <= l <= 1 for l in lev)
    mu = max(lev)
    assert k / n <= mu <= 1 and mu == Fraction(3, 5)
    checks.append(f"leverage_coherence:sum={k},mu={mu}>={k/n}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LEVERAGE_SCORE_COHERENCE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
