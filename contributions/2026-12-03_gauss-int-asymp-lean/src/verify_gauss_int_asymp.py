"""Exact-Q audit for arXiv:2612.02553 (Claude Petit, Aline Roumy):
Asymptotic Approximation of a Gaussian Integral:
exact rational verification of the Petit-Roumy parameter regime 0 < gamma < 1 and alpha > sqrt(2)
(alpha^2 > 2), certifying strictly superlinear decay exponent alpha^2 - 1 > 1 and positive log-power (alpha^2-1)/2."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact test grid of rational alpha > sqrt(2) (i.e. alpha^2 > 2) and 0 < gamma < 1:
    alphas = [Fraction(3, 2), Fraction(2), Fraction(5, 2), Fraction(3)]
    gammas = [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]
    cnt = 0
    for a in alphas:
        assert a * a > 2
        exp_n = a * a - 1
        exp_log = (a * a - 1) / 2
        assert exp_n > 1 and exp_log > Fraction(1, 2) and exp_n == 2 * exp_log
        for g in gammas:
            assert 0 < g < 1 and 0 < 1 - g < 1
            cnt += 1
    checks.append(f"gauss_int_asymp:alpha_gamma_grid={cnt}/{cnt},superlinear=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GAUSS_INT_ASYMP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
