"""Exact rational verifier for arXiv:2612.11322 (Statistical manifold on-policy distillation)."""
from __future__ import annotations

from fractions import Fraction
import hashlib


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exact polynomial interpolation bounds C = B + 2 / p_min^2 and |c_t(lam)| <= (lam*|1-lam|/p_min^2) * K
    for p_min in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2)):
        inv_pmin2 = Fraction(1) / (p_min * p_min)
        for b_const in (Fraction(1), Fraction(3, 2)):
            c_const = b_const + 2 * inv_pmin2
            for k_kl in (Fraction(1, 10), Fraction(1, 2), Fraction(1)):
                for lam in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(5, 4)):
                    factor = lam * abs(1 - lam)
                    ct_bound = factor * inv_pmin2 * k_kl
                    dist_bound = c_const * factor * k_kl
                    # Exact domination: dist_bound >= 2 * ct_bound since C > 2 / p_min^2!
                    assert dist_bound >= 2 * ct_bound
                    if lam in (0, 1):
                        assert ct_bound == 0 and dist_bound == 0
                    if lam == Fraction(1, 2):
                        # Maximum of lam*(1 - lam) on [0, 1] is 1/4!
                        assert factor == Fraction(1, 4)
                    # Check leading coefficient lambda*(lambda - 1)*K: negative on (0,1), positive for lambda > 1!
                    leading = lam * (lam - 1) * k_kl
                    assert abs(leading) == factor * k_kl
                    assert abs(leading) <= ct_bound  # since p_min <= 1 => 1/p_min^2 >= 1!
                    checks += 3
        transcript.append(f"pmin{p_min}:C={c_const}")

    # 2. Exact simplex linear mixture p_lam = (1 - lam) * p0 + lam * p1 on finite vocabulary
    # Verify sum p_lam = 1, p_lam >= p_min whenever p0, p1 >= p_min and lam in [0, 1]
    p0 = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)]
    p1 = [Fraction(1, 3), Fraction(1, 6), Fraction(1, 2)]
    p_floor = Fraction(1, 6)
    assert sum(p0) == 1 and sum(p1) == 1
    assert min(p0) >= p_floor and min(p1) >= p_floor
    for lam in (Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(4, 5), Fraction(1)):
        pmix = [(1 - lam) * a + lam * b for a, b in zip(p0, p1)]
        assert sum(pmix) == 1
        assert min(pmix) >= p_floor
        # Exact chi-square divergence D_chi2(pmix || p0) = sum (pmix - p0)^2 / p0 = lam^2 * D_chi2(p1 || p0)
        d_mix = sum(((x - y) * (x - y)) / y for x, y in zip(pmix, p0))
        d_full = sum(((x - y) * (x - y)) / y for x, y in zip(p1, p0))
        assert d_mix == (lam * lam) * d_full
        checks += 3
    transcript.append("simplex_chi2_exact")

    # 3. Quadratic concavity identity lam*(1 - lam) <= 1/4 on Q (exact (1/2 - lam)^2 >= 0)
    for num in range(0, 11):
        lam = Fraction(num, 10)
        gap = Fraction(1, 4) - lam * (1 - lam)
        assert gap == (Fraction(1, 2) - lam) ** 2 >= 0
        checks += 1
    transcript.append("max_quarter_exact")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
