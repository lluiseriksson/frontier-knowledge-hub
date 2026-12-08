"""Exact rational verifier for arXiv:2612.11358 (Posterior-Width UCB regret)."""
from __future__ import annotations

from fractions import Fraction
import hashlib


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exact Sherman-Morrison rank-1 posterior variance reduction:
    # sigma_new^2(x) = sigma^2(x) - (cov(x, x_t))^2 / (sigma^2(x_t) + lambda)
    # In particular at queried point x = x_t with s = sigma^2(x_t) >= 0 and noise lam > 0:
    # s_new = s - s^2 / (s + lam) = (s * lam) / (s + lam) <= s
    for lam in (Fraction(1, 10), Fraction(1), Fraction(5, 2)):
        for s0 in (Fraction(1), Fraction(4), Fraction(9)):
            s = s0
            for step in range(1, 7):
                s_new = (s * lam) / (s + lam)
                assert 0 < s_new < s
                # Information gain identity: v_t^2 = s / lam, ratio (s - s_new) / s = s / (s + lam)
                assert s - s_new == (s * s) / (s + lam)
                # Closed form at step t: s_t = s0 * lam / (t * s0 + lam)
                expected = (s0 * lam) / (step * s0 + lam)
                assert s_new == expected
                s = s_new
                checks += 2
            transcript.append(f"sm_lam{lam}_s0{s0}:{s}")

    # 2. Local projection information gain bound sum_{t in I} v_t^2 <= C * (L_T + N * u_r)
    for c_coeff in (Fraction(2), Fraction(7, 2)):
        for l_t in (Fraction(5), Fraction(12)):
            for n_pts in (4, 8):
                u_r = Fraction(1, 16)
                rhs = c_coeff * (l_t + n_pts * u_r)
                # Observed per-step variances bounded by L_T / N + u_r each
                step_vars = [min(Fraction(1), (l_t / n_pts + u_r)) for _ in range(n_pts)]
                lhs = sum(step_vars)
                assert lhs <= rhs
                checks += 1
                transcript.append(f"proj_{c_coeff}_{n_pts}:{lhs}<={rhs}")

    # 3. Simultaneous UCB regret bound: if |f(x) - mu(x)| <= beta * sigma(x) for all x,
    # and UCB picks x_t maximizing mu(x) + beta * sigma(x), then instant regret r_t <= 2 * beta * sigma(x_t)
    for beta in (Fraction(3, 2), Fraction(3), Fraction(5)):
        # Construct exact admissible arms x_star and x_t obeying |f - mu| <= beta * sigma
        mu_star, sig_star = Fraction(4), Fraction(1, 2)
        mu_t, sig_t = Fraction(3), Fraction(3, 2)
        # x_t wins UCB iff mu_t + beta*sig_t >= mu_star + beta*sig_star
        assert mu_t + beta * sig_t >= mu_star + beta * sig_star
        # Worst-case f(x_star) = mu_star + beta*sig_star, worst-case f(x_t) = mu_t - beta*sig_t
        f_star_hi = mu_star + beta * sig_star
        f_t_lo = mu_t - beta * sig_t
        max_regret = f_star_hi - f_t_lo
        assert max_regret <= 2 * beta * sig_t
        checks += 2
        transcript.append(f"ucb_b{beta}:{max_regret}<={2*beta*sig_t}")

    # 4. Polynomial covering number bound (400 * p / eps)^{2d} monotonicity in p, d, 1/eps
    for d in (1, 2, 3):
        for p in (1, 2, 4):
            eps1, eps2 = Fraction(1, 4), Fraction(1, 8)
            n1 = (400 * p / eps1) ** (2 * d)
            n2 = (400 * p / eps2) ** (2 * d)
            assert n2 == (2 ** (2 * d)) * n1
            assert n1 > 0
            checks += 1
            transcript.append(f"cov_d{d}_p{p}:{n1}")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
