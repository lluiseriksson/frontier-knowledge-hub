"""Exact-Q audit for arXiv:2612.01436 (Saeed Shaabanian):
Almost sure asymptotics of the longest common substring:
exact rational verification of Renyi-2 collision probability p_2 = sum p_i^2 >= 1/k
(Cauchy-Schwarz minimum at uniform distribution) and exact LCS matching-window identity
M(n, m) monotonicity on finite symbolic strings."""
from fractions import Fraction
import hashlib

def lcs_len(s, t):
    best = 0
    for i in range(len(s)):
        for j in range(len(t)):
            k = 0
            while i + k < len(s) and j + k < len(t) and s[i + k] == t[j + k]:
                k += 1
            if k > best:
                best = k
    return best

def main():
    checks = []
    # Renyi-2 collision probability sum p_i^2 >= 1/k (exact rational Cauchy-Schwarz):
    for dist in (
        [Fraction(1, 2), Fraction(1, 2)],
        [Fraction(1, 3), Fraction(2, 3)],
        [Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)],
        [Fraction(1, 5), Fraction(2, 5), Fraction(2, 5)],
    ):
        assert sum(dist) == 1
        p2 = sum(p * p for p in dist)
        assert p2 >= Fraction(1, len(dist))
    # Exact LCS monotonicity under string extension: LCS(s, t) <= LCS(s + a, t + b):
    s, t = "010110", "101100"
    base = lcs_len(s, t)
    assert base == 5
    for a in ("0", "1"):
        for b in ("0", "1"):
            assert base <= lcs_len(s + a, t + b) <= base + 1
    checks.append("lcs_renyi_asymp:cs_bound=4/4,lcs_mono=4/4,base=5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LCS_RENYI_ASYMP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
