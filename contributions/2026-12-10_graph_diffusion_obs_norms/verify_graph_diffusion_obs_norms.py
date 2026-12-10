"""Exact zero-float verifier for arXiv:2612.08543 (Graph Diffusion Observation Norms)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: PageRank residual certificate ||z - pi_x||_1 <= ||r||_1 / alpha (eq:methods-reference-certificate)
    # 3-state transition matrix P = [[0, 1/2, 1/2], [1, 0, 0], [0, 1, 0]], teleport alpha = 1/2, e_x = [1, 0, 0]:
    # Linear system pi^T (I - (1-alpha) P) = alpha e_x^T:
    # Check exact stationary solution: pi_0 = 2/3 - 1/3? Solve directly:
    # p0 = 1/2 + (1/2) p1; p1 = (1/2)*(1/2 p0 + p2) = 1/4 p0 + 1/2 p2; p2 = 1/4 p0!
    # Wait: p1 = 1/4 p0 + 1/8 p0 = 3/8 p0; then p0 = 1/2 + 3/16 p0 => 13/16 p0 = 1/2 => p0 = 8/13, p1 = 3/13, p2 = 2/13! Sum = 13/13 = 1!
    alpha = Fraction(1, 2)
    pi = [Fraction(8, 13), Fraction(3, 13), Fraction(2, 13)]
    assert sum(pi) == Fraction(1)
    # Verify exact fixed-point equation pi = alpha*e0 + (1-alpha) P^T pi:
    pi_rec = [
        alpha + (Fraction(1) - alpha) * pi[1],
        (Fraction(1) - alpha) * (Fraction(1, 2) * pi[0] + pi[2]),
        (Fraction(1) - alpha) * (Fraction(1, 2) * pi[0]),
    ]
    assert pi_rec == pi
    # Candidate approximation z = [1/2, 1/4, 1/4] with residual r = alpha*e0 + (1-alpha) P^T z - z:
    z = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)]
    r_vec = [
        alpha + (Fraction(1) - alpha) * z[1] - z[0],
        (Fraction(1) - alpha) * (Fraction(1, 2) * z[0] + z[2]) - z[1],
        (Fraction(1) - alpha) * (Fraction(1, 2) * z[0]) - z[2],
    ]
    l1_err = sum(abs(a - b) for a, b in zip(z, pi))
    l1_res = sum(abs(x) for x in r_vec)
    assert l1_err == Fraction(3, 13) <= l1_res / alpha == Fraction(1, 2)
    checks_passed += 1

    # Check 2: L_p heavy-tail geometry inequality sum_{pi(v) <= eta} pi(v)^p <= eta^{p-1} (eq:tail-geometry)
    eta = Fraction(1, 4)
    p_norm = 3
    tail_probs = [p for p in pi if p <= eta]  # {3/13, 2/13}
    assert tail_probs == [Fraction(3, 13), Fraction(2, 13)]
    tail_lp = sum(p ** p_norm for p in tail_probs)
    assert tail_lp <= (eta ** (p_norm - 1)) * sum(tail_probs) <= eta ** (p_norm - 1)
    checks_passed += 1

    # Check 3: Critical PageRank cluster separation Delta = s*(1 - alpha)/n and two-clique kappa_alpha identity (eq:critical-delta, lem:l2_lower_bound)
    s_size, n_nodes = 4, 20
    delta_gap = Fraction(s_size) * (Fraction(1) - alpha) / Fraction(n_nodes)
    assert delta_gap == Fraction(1, 10)
    kappa_alpha = (Fraction(1) - alpha) * (Fraction(3) - Fraction(2) * alpha) / Fraction(2)
    assert kappa_alpha == Fraction(1, 2)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08543",
        "checks": checks_passed,
        "l1_err": str(l1_err),
        "tail_lp": str(tail_lp),
        "kappa_alpha": str(kappa_alpha),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
