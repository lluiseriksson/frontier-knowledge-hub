"""Exact-Q audit for arXiv:2612.03869 (Nassim Nicholas Taleb):
Maximum Ignorance Probability and Rare Events:
exact rational verification of Laplace's Rule of Succession vs zero-frequency naive MLE
for m observed rare events in n trials:
naive MLE m/n == 0 when m = 0 (falsely assigning zero probability to unseen rare events!),
whereas uniform Beta(1, 1) Laplace posterior mean (m + 1)/(n + 2) is STRICTLY POSITIVE
(1 / (n + 2) > 0 at m = 0) and strictly lies inside (0, 1) for every 0 <= m <= n!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact comparison of naive frequency m/n vs Laplace maximum-ignorance estimate (m + 1)/(n + 2):
    # At m = 0 (unseen rare event after n trials): naive = 0, Laplace = 1 / (n + 2) > 0!
    for n in (1, 5, 10, 100, 1000):
        lap_0 = Fraction(1, n + 2)
        assert Fraction(0) < lap_0 < Fraction(1, n + 1)
    # Convex shrinkage toward 1/2: (m + 1)/(n + 2) == (n/(n+2))*(m/n) + (2/(n+2))*(1/2)!
    for n, m in ((10, 0), (10, 2), (10, 5), (10, 8), (10, 10)):
        lap = Fraction(m + 1, n + 2)
        shrink = Fraction(n, n + 2) * Fraction(m, n) + Fraction(2, n + 2) * Fraction(1, 2)
        assert lap == shrink and Fraction(0) < lap < Fraction(1)
    checks.append("taleb_max_ignorance:unseen_pos=5/5,shrink_half=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("TALEB_MAX_IGNORANCE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
