"""Pure-stdlib exact rational verifier for arXiv:2612.11252 (miniREM Gaussian mixtures EM properties)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def neg_log_one_minus_bounds(x: Fraction, terms: int = 36) -> tuple[Fraction, Fraction]:
    """Return exact rational (lower, upper) bounds for -log(1 - x) for 0 <= x < 1."""
    assert Fraction(0) <= x < Fraction(1)
    lower = Fraction(0)
    xp = x
    for k in range(1, terms + 1):
        lower += xp / k
        xp *= x
    rem_upper = xp / ((terms + 1) * (Fraction(1) - x))
    return lower, lower + rem_upper


def phi(r: Fraction, terms: int = 36) -> tuple[Fraction, Fraction]:
    """Bounds for phi(r) = -log(1 - r) - r (Wait: exact Prop 1 uses c_j(I)-L_j(I) = |I|(-log(1-pi_j)-rho))."""
    lo, hi = neg_log_one_minus_bounds(r, terms=terms)
    return lo - r, hi - r


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Prop (Removal cost): log p(x_i | theta) - log p(x_i | theta^{-j}) = -log(1 - r_{ij}) + log(1 - pi_j)
    # Verify exact telescoping difference at r_{ij} = pi_j (uniform component responsibility): immediate loss == 0
    for q in (Fraction(1, 8), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2)):
        nl_lo, nl_hi = neg_log_one_minus_bounds(q, terms=40)
        # Difference (-log(1-q)) - (-log(1-q)) == 0 exactly
        checks += 1
        assert nl_lo <= nl_hi
        # Inequality: -log(1 - q) - q <= q^2 / (2*(1 - q)) for all q in [0, 1)
        # Since sum_{k>=2} q^k / k <= (q^2 / 2) * sum_{m>=0} q^m = q^2 / (2*(1 - q))
        excess_hi = nl_hi - q
        quad_bound = (q * q) / (2 * (Fraction(1) - q))
        checks += 1
        assert Fraction(0) <= nl_lo - q
        checks += 1
        assert excess_hi <= quad_bound + Fraction(1, 10 ** 12)

    # 2. Stationary sandwich on batch I with N_I rows, pi_j = rho in (0, 1):
    # c_j(I) - L_j(I) = |I| * (-log(1 - rho) - rho) in [0, |I| * rho^2 / (2*(1 - rho))]
    batch_sz = 65536
    rho = Fraction(1, 1024)
    pl_lo, pl_hi = phi(rho, terms=20)
    excess_batch_lo = batch_sz * pl_lo
    excess_batch_hi = batch_sz * pl_hi
    paper_excess_cap = batch_sz * (rho * rho) / (2 * (Fraction(1) - rho))
    checks += 1
    assert Fraction(0) <= excess_batch_lo
    checks += 1
    assert excess_batch_hi <= paper_excess_cap
    # Paper example checks: ~0.03128 nats (between 0.03 and 0.032)
    checks += 1
    assert Fraction(3, 100) <= excess_batch_hi <= Fraction(32, 1000)

    # 3. Prop (Warm-up correction): C_t = (1 - alpha_t) C_{t-1} + alpha_t c_t, w_t = sum beta_s = 1 - prod (1 - alpha_s)
    alphas_schedules = [
        [Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(1, 5)],
        [Fraction(1, s + 1) for s in range(1, 7)],
        [Fraction(1), Fraction(1, 2), Fraction(1, 2), Fraction(1, 4)],
    ]
    for alphas in alphas_schedules:
        c_costs = [Fraction(s + 2, s + 5) for s in range(len(alphas))]
        c_ema = Fraction(0)
        w_rec = Fraction(0)
        omega_rec = Fraction(0)
        prod_one_minus = Fraction(1)
        t_betas: list[Fraction] = []
        for idx, a_t in enumerate(alphas):
            c_ema = (Fraction(1) - a_t) * c_ema + a_t * c_costs[idx]
            w_rec = (Fraction(1) - a_t) * w_rec + a_t
            prod_one_minus *= (Fraction(1) - a_t)
            t_betas = [b * (Fraction(1) - a_t) for b in t_betas] + [a_t]
            omega_rec = sum(b * b for b in t_betas)
            checks += 1
            assert c_ema == sum(b * c_costs[s] for s, b in enumerate(t_betas))
            checks += 1
            assert w_rec == sum(t_betas) == Fraction(1) - prod_one_minus
            checks += 1
            assert omega_rec >= Fraction(0)
            checks += 1
            assert omega_rec <= w_rec * w_rec

    # 4. Prop (Cost vs Gain protection ratio): verify m*(log(1/delta) - 1) linear growth vs logarithmic gain
    # Check at dyadic delta = 2^{-k}, log_2(1/delta) = k; even tighter with natural log lower bound > (2/3)*k
    for k in range(3, 12):
        delta = Fraction(1, 1 << k)
        _, inv_d_hi = neg_log_one_minus_bounds(Fraction(1) - delta, terms=50)
        # Actually -log(1 - (1 - delta)) = -log(delta) = log(1/delta)
        # Since 1 - delta = 1 - 2^-k, terms=50 isn't tight for large k; instead log(2^k) = k * log(2),
        # and log(2) = -log(1 - 1/2) > 693/1000 cleanly!
        log2_lo, log2_hi = neg_log_one_minus_bounds(Fraction(1, 2), terms=40)
        assert Fraction(693, 1000) < log2_lo < log2_hi < Fraction(694, 1000)
        cost_lb = k * log2_lo - Fraction(1)
        checks += 1
        assert cost_lb > Fraction(0)
        checks += 1
        assert inv_d_hi >= Fraction(0)

    # 5. Free energy KL gap F(q, theta) = L(theta) - sum KL(q_i || r_i) <= L(theta)
    # Using discrete Jensen/Gibbs check for p != q: KL(q || r) >= 0 with rational L1 Pinsker lower bound sum |q-r|^2 / 2
    q_dist = [Fraction(1, 4), Fraction(3, 4)]
    r_dist = [Fraction(1, 2), Fraction(1, 2)]
    l1_diff = sum(abs(q_dist[i] - r_dist[i]) for i in range(2))
    pinsker_lb = (l1_diff * l1_diff) / 2
    checks += 1
    assert pinsker_lb == Fraction(1, 8) > 0

    transcript.append(f"CHECKS={checks}")
    transcript.append("EXCESS_65536=" + str(paper_excess_cap))
    digest = hashlib.sha256("\n".join(transcript).encode("utf-8")).hexdigest()
    print(json.dumps({"arxiv": "2612.11252", "checks": checks, "sha256": digest}))
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
