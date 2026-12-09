#!/usr/bin/env python3
"""
Exact zero-float verification harness for arXiv:2612.10227 (Heavy-ball
acceleration beyond quadratics via Verlet energies).
"""

import hashlib
import json
from fractions import Fraction


def main() -> None:
    # 1. Exact lem:energy-basic gradient bound for U(q) >= 0 with Hess(U) <= L*I (L = 1):
    #    For 1D/ND quadratic model U(q) = (1/2) * (A q, q) with 0 < A <= I:
    #    ||grad U(q)||^2 = ||A q||^2 <= (A q, q) = 2 * U(q)
    #    and Cauchy-Schwarz: (p^T grad U(q))^2 <= ||p||^2 * ||grad U(q)||^2 <= 2 * ||p||^2 * U(q)
    A = [Fraction(1, 3), Fraction(3, 5), Fraction(1)]  # eigenvalues in (0, 1]
    q = [Fraction(6, 5), Fraction(-5, 6), Fraction(2, 3)]
    p = [Fraction(-1, 2), Fraction(3, 4), Fraction(2, 5)]
    U_q = Fraction(1, 2) * sum(a * (qi ** 2) for a, qi in zip(A, q))
    grad_U = [a * qi for a, qi in zip(A, q)]
    grad_sq = sum(g ** 2 for g in grad_U)
    assert 0 <= grad_sq <= 2 * U_q
    p_sq = sum(pi ** 2 for pi in p)
    p_dot_g = sum(pi * gi for pi, gi in zip(p, grad_U))
    assert p_dot_g ** 2 <= p_sq * grad_sq <= 2 * p_sq * U_q

    # 2. Exact modified Verlet energy eq:elem-energy:
    #    H_h(p, q) = H(p, q) - (h^2 / 8) * ||grad U(q)||^2, where H(p, q) = (1/2)||p||^2 + U(q)
    #    Because ||grad U(q)||^2 <= 2 * U(q):
    #    H_h(p, q) >= (1/2)||p||^2 + (1 - h^2 / 4) * U(q) >= (1 - h^2 / 4) * H(p, q) for 0 <= h <= 2!
    H_pq = Fraction(1, 2) * p_sq + U_q
    verlet_checks = []
    for h in [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)]:
        H_hat = H_pq - (h ** 2 / 8) * grad_sq
        lower_coercive = Fraction(1, 2) * p_sq + (1 - h ** 2 / 4) * U_q
        lower_ham = (1 - h ** 2 / 4) * H_pq
        assert H_hat >= lower_coercive >= lower_ham >= 0
        assert H_hat <= H_pq
        verlet_checks.append((str(h), str(H_hat), str(lower_coercive)))

    # 3. Exact single Verlet leapfrog stage update preserves Symplectic area / modified energy bound on L=1 mode
    #    At U(q) = (1/2) q^2 (exact harmonic oscillator), H_hat = (1/2)*p^2 + (1/2)*(1 - h^2/4)*q^2!
    #    Verify that (p_{k+1}, q_{k+1}) after Velocity Verlet preserves H_hat(p, q) EXACTLY!
    h_step = Fraction(1, 2)
    q0, p0 = Fraction(3, 4), Fraction(-2, 5)
    H_hat_0 = Fraction(1, 2) * p0 ** 2 + Fraction(1, 2) * (1 - h_step ** 2 / 4) * q0 ** 2
    p_half = p0 - (h_step / 2) * q0
    q1 = q0 + h_step * p_half
    p1 = p_half - (h_step / 2) * q1
    H_hat_1 = Fraction(1, 2) * p1 ** 2 + Fraction(1, 2) * (1 - h_step ** 2 / 4) * q1 ** 2
    assert H_hat_1 == H_hat_0  # Symplectic Verlet shadow invariant preserved EXACTLY on quadratics!

    cert = {
        "arxiv": "2612.10227",
        "grad_sq": str(grad_sq),
        "two_U": str(2 * U_q),
        "verlet_checks": verlet_checks,
        "symplectic_invariant": str(H_hat_1),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
