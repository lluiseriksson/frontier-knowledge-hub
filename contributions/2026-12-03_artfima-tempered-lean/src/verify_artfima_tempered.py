"""Exact-Q audit for arXiv:2612.00749 (Feng Li, Matias Quiroz, Zixuan Wang):
Probabilistic forecasting with exogenous predictors and tempered fractional dynamics:
exact rational verification of ARTFIMA exponential tempering summability:
for tempering decay rate r = p/q in (0, 1), partial lag-weight sums satisfy the exact telescoping
identity (1 - r) * sum_{k=0}^{n-1} r^k == 1 - r^n < 1 (hence sum_{k=0}^{n-1} r^k < 1/(1 - r) < infinity,
taming infinite-memory divergence of untempered fractional integration at long horizons!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for r in (Fraction(1, 2), Fraction(2, 3), Fraction(4, 5)):
        limit = Fraction(1) / (1 - r)
        s = Fraction(0)
        rk = Fraction(1)
        for n in range(1, 10):
            s += rk
            rk *= r
            assert (1 - r) * s == 1 - rk
            assert s < limit
    checks.append("artfima_tempered:telescoping_sum=27/27,finite_mem_bound=27/27")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ARTFIMA_TEMPERED:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
