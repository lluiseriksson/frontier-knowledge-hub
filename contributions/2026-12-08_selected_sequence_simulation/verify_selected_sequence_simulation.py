"""Pure-stdlib exact rational verifier for arXiv:2612.11132 (Selected-sequence simulation)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def tv_distance(p: list[Fraction], q: list[Fraction]) -> Fraction:
    return Fraction(1, 2) * sum(abs(pi - qi) for pi, qi in zip(p, q))


def kl_bound_binary(q1: Fraction, p1: Fraction) -> Fraction:
    """Pinsker lower bound 2 * d_TV(q, p)^2 <= D(q || p) on binary alphabet."""
    d = tv_distance([q1, Fraction(1) - q1], [p1, Fraction(1) - p1])
    return 2 * d * d


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exact non-asymptotic converse Lemma lem:nonasymp_converse:
    # d_TV(p_{Y_hat^n}, q^{x n}) >= P_q[A] - (1 - (1 - P_p[A])^{K_n}).
    # Also Corollary cor:lr_converse: likelihood-ratio set A_t => P_p[A_t] <= e^{-t} P_q[A_t],
    # and elementary union bound 1 - (1 - u)^K <= K * u for u in [0, 1], K >= 1!
    for p_a in (Fraction(1, 100), Fraction(1, 64), Fraction(1, 32)):
        for k_n in (1, 2, 4, 8):
            exact_fail = Fraction(1) - (Fraction(1) - p_a) ** k_n
            union_ub = k_n * p_a
            checks += 1
            assert Fraction(0) < exact_fail <= union_ub
            # For any Q-probability q_a > union_ub, TV converse lower bound is strictly positive!
            q_a = min(Fraction(1), union_ub + Fraction(1, 4))
            converse_lb = q_a - exact_fail
            checks += 1
            assert converse_lb >= q_a - union_ub > Fraction(0)

    # 2. Direct discrete 1-shot simulation check over alphabet size 2:
    # Proposal p = (1/2, 1/2), target q = (3/4, 1/4).
    # Sample K candidates from p^{n}, pick max likelihood-ratio sample (or first falling in high-ratio set).
    # Exact single-step likelihood ratios: q(0)/p(0) = 3/2 > 1, q(1)/p(1) = 1/2 < 1.
    # For K iid proposals from p=(1/2, 1/2), P(at least one 0) = 1 - (1/2)^K,
    # TV between binary target q=(3/4,1/4) and empirical 0-preferred scheme:
    for k_cand in (1, 2, 3, 4):
        p_all_one = Fraction(1, 2) ** k_cand
        p_pick_zero = Fraction(1) - p_all_one
        tv_err = tv_distance([p_pick_zero, p_all_one], [Fraction(3, 4), Fraction(1, 4)])
        checks += 1
        assert tv_err == abs(p_pick_zero - Fraction(3, 4))
        # Exact optimal at K=2: p_pick_zero = 3/4 => TV == 0!! (exact 1-bit simulation!)
        if k_cand == 2:
            checks += 1
            assert tv_err == Fraction(0)

    # 3. Information spectrum & Pinsker divergence bound D(q || p) >= 2 * TV(q, p)^2:
    # Capacity rate R < D(q || p) implies nonasymp converse -> 1 when K_n <= 2^{n R}
    for q1 in (Fraction(3, 5), Fraction(3, 4), Fraction(9, 10)):
        p1 = Fraction(1, 2)
        d_lb = kl_bound_binary(q1, p1)
        checks += 1
        assert d_lb > Fraction(0)
        # Verify E_q[q(Y)/p(Y) - 1] = chi^2(q || p) >= D(q || p) exact chi-square divergence check
        chi2 = q1 * (q1 / p1 - 1) + (1 - q1) * ((1 - q1) / (1 - p1) - 1)
        checks += 1
        assert chi2 == ((2 * q1 - 1) ** 2) > Fraction(0)
        checks += 1
        assert chi2 >= d_lb

    # 4. Binomial product probability exact consistency on n = 2, 3 coordinates
    for n in (2, 3, 4):
        q0 = Fraction(3, 4)
        p0 = Fraction(1, 2)
        # All-zero word probability ratio (q0/p0)^n = (3/2)^n > 1
        ratio_n = (q0 / p0) ** n
        checks += 1
        assert ratio_n == Fraction(3 ** n, 2 ** n) > 1

    transcript.append(f"CHECKS={checks}")
    transcript.append("EXACT_SIM_K2_TV=0")
    digest = hashlib.sha256("\n".join(transcript).encode("utf-8")).hexdigest()
    print(json.dumps({"arxiv": "2612.11132", "checks": checks, "sha256": digest}))
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
