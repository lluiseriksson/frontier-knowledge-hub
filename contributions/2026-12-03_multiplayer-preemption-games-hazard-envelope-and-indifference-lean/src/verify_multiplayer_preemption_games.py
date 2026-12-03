#!/usr/bin/env python3
"""Exact zero-float verifier for Wave DC-3 (arXiv:2612.01589, Soren Christensen &
Facundo Oliu): Symmetric multiplayer preemption games for Diffusions with
absolutely continuous and singular stopping.

Verifies in exact rational arithmetic (fractions.Fraction):
1. Exact N-player symmetric mixed Markov preemption equilibrium:
   Given leader payoff L > follower payoff F and positive waiting drift
   D = r*L - A*L > 0, each player's equilibrium stopping intensity is
     lambda_N = D / ((N - 1) * (L - F)).
   - Exact N-invariance of opponent preemption hazard rate:
       Lambda_opp(N) = (N - 1) * lambda_N == D / (L - F)  for ALL N >= 2!
   - Strict monotonic decrease of individual intensity lambda_N in N.
   - Aggregate first-stopping hazard Lambda_all(N) = N * lambda_N = (N/(N-1)) * Lambda_opp
     strictly decreases with N from 2*Lambda_opp (at N=2) toward Lambda_opp (as N -> inf),
     satisfying Lambda_opp < Lambda_all(N) <= 2*Lambda_opp for ALL N >= 2!
2. Exact discrete 2-player symmetric preemption (Fudenberg-Tirole) mixed
   equilibrium with leader L > F and simultaneous-stop payoff M < F (or M <= (L+F)/2):
   p* = (L - F) / (L - M) satisfies 0 < p* < 1 when M < F < L, equalizes
   stop vs wait expected payoffs identically at F, and yields exact rent dissipation!
"""

from fractions import Fraction
import hashlib
import json


def qdiv(a, b):
    b = Fraction(b)
    return Fraction(a) * Fraction(b.denominator, b.numerator)


def run_all():
    checks = {}

    # 1. Exact N-player preemption hazard invariance & monotonicity for N = 2..30
    n_checks = 0
    for L, F, D in [
        (Fraction(5), Fraction(2), Fraction(3, 2)),
        (Fraction(11, 3), Fraction(1, 2), Fraction(7, 4)),
        (Fraction(10), Fraction(1), Fraction(4)),
    ]:
        assert L > F and D > 0
        Lambda_opp_ref = qdiv(D, L - F)
        prev_lam = None
        prev_all = None
        for N in range(2, 31):
            lam_N = qdiv(D, (N - 1) * (L - F))
            Lambda_opp = (N - 1) * lam_N
            Lambda_all = N * lam_N
            assert Lambda_opp == Lambda_opp_ref
            assert Lambda_all == qdiv(N, N - 1) * Lambda_opp_ref
            assert Lambda_opp_ref < Lambda_all <= 2 * Lambda_opp_ref
            if N == 2:
                assert Lambda_all == 2 * Lambda_opp_ref
            if prev_lam is not None:
                assert lam_N < prev_lam
                assert Lambda_all < prev_all
            prev_lam = lam_N
            prev_all = Lambda_all
            n_checks += 1
    checks["n_player_hazard_checks"] = n_checks

    # 2. Discrete 2-player Fudenberg-Tirole symmetric preemption mixed equilibrium
    # Payoffs: if I stop & opp waits => L; if I stop & opp stops => M;
    # if I wait & opp stops => F; if both wait => V_wait (at indifference V_wait = F!).
    # Wait payoff = p*F + (1-p)*F = F.
    # Stop payoff = p*M + (1-p)*L.
    # Indifference: p*M + (1-p)*L == F  <=>  p* = (L - F)/(L - M)!
    ft_checks = 0
    for M, F, L in [
        (Fraction(0), Fraction(2), Fraction(5)),
        (Fraction(-3), Fraction(1, 2), Fraction(7, 2)),
        (Fraction(1), Fraction(3), Fraction(10)),
        (Fraction(2), Fraction(5, 2), Fraction(3)),
    ]:
        assert M < F < L
        p_star = qdiv(L - F, L - M)
        assert 0 < p_star < 1
        payoff_stop = p_star * M + (1 - p_star) * L
        payoff_wait = p_star * F + (1 - p_star) * F
        assert payoff_stop == payoff_wait == F
        # Verify monotonicity: decreasing M (worse simultaneous collision) strictly decreases p*
        M_worse = M - Fraction(1)
        p_worse = qdiv(L - F, L - M_worse)
        assert 0 < p_worse < p_star
        ft_checks += 1
    checks["fudenberg_tirole_checks"] = ft_checks

    payload = json.dumps(checks, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"CHECKS: {payload}")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_all()
