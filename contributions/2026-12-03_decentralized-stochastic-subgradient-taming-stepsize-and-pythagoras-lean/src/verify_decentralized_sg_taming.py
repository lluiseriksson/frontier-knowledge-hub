#!/usr/bin/env python3
"""Exact zero-float verifier for Wave DC-1 (arXiv:2612.01916, Hao Wu, Chao Yin,
Yuhong Dai): Full-Space Last-Iterate Convergence and Residual Taming for
Decentralized Stochastic Subgradient Methods.

Verifies in exact rational arithmetic (fractions.Fraction):
1. Unbounded linear-growth subgradient contraction under mu-strong convexity:
   For ||g_k||^2 <= 2*G0^2 + 2*G1^2 * ||x_k - x*||^2 and <g_k, x_k - x*> >= (mu/2)||x_k - x*||^2,
   the step-size contraction factor is
     q(eta) = 1 - mu*eta + 2*G1^2 * eta^2.
   - Strict contraction q(eta) < 1 holds IF AND ONLY IF 0 < eta < mu / (2*G1^2).
   - Unique global minimum at eta* = mu / (4*G1^2) with exact contraction
     q(eta*) = 1 - mu^2 / (8*G1^2), verified via exact square completion:
     q(eta) - q(eta*) = 2*G1^2 * (eta - eta*)^2 >= 0!
2. Exact decentralized consensus orthogonal variance decomposition (Pythagoras):
   For m agents with states x_1, ..., x_m and consensus average xbar = (1/m) sum x_i,
     sum_{i=1}^m (x_i - x*)^2 = m*(xbar - x*)^2 + sum_{i=1}^m (x_i - xbar)^2.
3. Exact doubly-stochastic gossip matrix W average preservation & consensus
   variance contraction: (W x)bar == xbar identically, and for W = (1-a)I + a*(11^T/m)
   with 0 < a <= 1, consensus variance contracts by exact factor (1 - a)^2!
"""

from fractions import Fraction
import hashlib
import json


def qdiv(a, b):
    b = Fraction(b)
    return Fraction(a) * Fraction(b.denominator, b.numerator)


def run_all():
    checks = {}

    # 1. Step-size stability threshold & exact optimal contraction q(eta*) = 1 - mu^2/(8*G1^2)
    step_checks = 0
    for mu in (Fraction(1, 2), Fraction(1), Fraction(3), Fraction(5, 2)):
        for G1 in (Fraction(1), Fraction(2), Fraction(3, 2), Fraction(5)):
            eta_max = qdiv(mu, 2 * G1 * G1)
            eta_star = qdiv(mu, 4 * G1 * G1)
            q_star = Fraction(1) - qdiv(mu * mu, 8 * G1 * G1)
            for frac in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1), Fraction(5, 4)):
                eta = frac * eta_max
                q = Fraction(1) - mu * eta + 2 * G1 * G1 * eta * eta
                # Exact square completion identity
                assert q - q_star == 2 * G1 * G1 * (eta - eta_star) ** 2
                assert q >= q_star
                if frac < 1:
                    assert q < 1
                elif frac == 1:
                    assert q == 1
                else:
                    assert q > 1
                step_checks += 1
    checks["stepsize_contraction_checks"] = step_checks

    # 2. Exact consensus orthogonal decomposition & doubly-stochastic gossip contraction
    gossip_checks = 0
    agent_states = [
        [Fraction(1), Fraction(3), Fraction(-2), Fraction(6)],
        [Fraction(5, 2), Fraction(-1, 3), Fraction(7, 4), Fraction(0), Fraction(2)],
        [Fraction(-4), Fraction(-4), Fraction(-4)],
    ]
    for xs in agent_states:
        m = len(xs)
        xbar = qdiv(sum(xs), m)
        for xstar in (Fraction(0), Fraction(3, 2), Fraction(-5)):
            lhs = sum((x - xstar) ** 2 for x in xs)
            rhs = m * (xbar - xstar) ** 2 + sum((x - xbar) ** 2 for x in xs)
            assert lhs == rhs
            gossip_checks += 1
        var0 = sum((x - xbar) ** 2 for x in xs)
        # Apply symmetric doubly-stochastic gossip W = (1 - a) I + a * (1 1^T / m)
        for a in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
            ys = [(1 - a) * x + a * xbar for x in xs]
            ybar = qdiv(sum(ys), m)
            assert ybar == xbar
            var1 = sum((y - ybar) ** 2 for y in ys)
            assert var1 == (1 - a) ** 2 * var0
            assert var1 <= var0
            gossip_checks += 1
    checks["consensus_gossip_checks"] = gossip_checks

    payload = json.dumps(checks, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"CHECKS: {payload}")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_all()
