"""Exact-Q audit for arXiv:2612.01374 (Lorenzo Tedesco):
Nonparametric identification and estimation of Archimedean copula models for dependent censoring
with one excluded covariate:
exact rational verification of the Clayton(theta=1) Archimedean survival copula
C_1(u, v) = (u * v) / (u + v - u * v) on (0, 1]^2:
satisfies exact positive-quadrant dependence u*v <= C_1(u, v) <= min(u, v) (strictly exceeding
independent Kaplan-Meier product u*v whenever 0 < u, v < 1, quantifying dependent-censoring bias!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    grid = [Fraction(1, 5), Fraction(2, 5), Fraction(1, 2), Fraction(3, 5), Fraction(4, 5)]
    cnt = 0
    for u in grid:
        for v in grid:
            c1 = (u * v) / (u + v - u * v)
            assert u * v < c1 < min(u, v)
            # Exact excess over independence C_1(u, v) - u*v == u*v*(1 - u)*(1 - v) / (u + v - u*v) > 0:
            assert c1 - u * v == (u * v * (1 - u) * (1 - v)) / (u + v - u * v)
            cnt += 1
    checks.append(f"arch_copula_censor:clayton1_pqd_and_fh={cnt}/{cnt}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ARCH_COPULA_CENSOR:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
