"""Exact rational verifier for projective belief overlap, Bayesian POMDP filtering, and discounted span bounds (arXiv:2612.09528)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def proj_overlap(xi: list[Fraction], zeta: list[Fraction]) -> Fraction:
    """Largest lambda >= 0 with xi - lambda*zeta >= 0 componentwise."""
    if any(zeta[i] > 0 and xi[i] == 0 for i in range(len(xi))):
        return Fraction(0)
    return min(xi[i] / zeta[i] for i in range(len(xi)) if zeta[i] > 0)


def bayes_filter(psi: list[Fraction], q_slice: list[list[Fraction]]) -> tuple[Fraction, list[Fraction]]:
    n = len(psi)
    unnorm = [sum(psi[i] * q_slice[i][j] for i in range(n)) for j in range(n)]
    prob = sum(unnorm)
    if prob == 0:
        return Fraction(0), [Fraction(0)] * n
    return prob, [u / prob for u in unnorm]


def main() -> None:
    checks = 0

    # Check 1: lem:concavity exact projective decomposition & pointwise concave value span bound
    xi = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    zeta = [Fraction(2, 5), Fraction(2, 5), Fraction(1, 5)]
    assert sum(xi) == 1 and sum(zeta) == 1
    lam = proj_overlap(xi, zeta)
    assert lam == Fraction(5, 6)
    mu = [(xi[i] - lam * zeta[i]) / (1 - lam) for i in range(3)]
    assert all(m >= 0 for m in mu) and sum(mu) == 1
    assert [lam * zeta[i] + (1 - lam) * mu[i] for i in range(3)] == xi

    alpha_vecs = [
        [Fraction(3), Fraction(1), Fraction(4)],
        [Fraction(2), Fraction(5), Fraction(1)],
        [Fraction(0), Fraction(3), Fraction(6)],
    ]

    def h(p: list[Fraction]) -> Fraction:
        return min(sum(v[i] * p[i] for i in range(3)) for v in alpha_vecs)

    lam_rev = proj_overlap(zeta, xi)
    assert lam_rev == Fraction(4, 5)
    nu = [(zeta[i] - lam_rev * xi[i]) / (1 - lam_rev) for i in range(3)]
    assert all(m >= 0 for m in nu) and sum(nu) == 1

    pts = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
        xi, zeta, mu, nu,
    ]
    vals = [h(p) for p in pts]
    span_h = max(vals) - min(vals)
    assert h(xi) >= lam * h(zeta) + (1 - lam) * h(mu)
    assert h(zeta) >= lam_rev * h(xi) + (1 - lam_rev) * h(nu)
    assert h(xi) - h(zeta) <= (1 - lam_rev) * span_h
    assert h(zeta) - h(xi) <= (1 - lam) * span_h
    checks += 1

    # Check 2: eq:filter exact stochastic POMDP filter normalization & eq:finite-span bound
    q0 = [
        [Fraction(1, 4), Fraction(1, 8), Fraction(1, 8)],
        [Fraction(1, 6), Fraction(1, 6), Fraction(1, 6)],
        [Fraction(1, 5), Fraction(1, 10), Fraction(1, 5)],
    ]
    q1 = [
        [Fraction(1, 8), Fraction(1, 4), Fraction(1, 8)],
        [Fraction(1, 6), Fraction(1, 3), Fraction(0)],
        [Fraction(1, 10), Fraction(1, 5), Fraction(1, 5)],
    ]
    for i in range(3):
        assert sum(q0[i]) + sum(q1[i]) == 1

    p0, b0 = bayes_filter(xi, q0)
    p1, b1 = bayes_filter(xi, q1)
    assert p0 + p1 == 1
    assert sum(b0) == 1 and sum(b1) == 1
    assert p0 == Fraction(1, 2) and p1 == Fraction(1, 2)

    osc_c = Fraction(7, 2)
    k = 3
    gamma = Fraction(1, 8)
    spans = []
    for beta in (Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)):
        num = osc_c * sum(beta ** t for t in range(k))
        den = 1 - (beta ** k) * (1 - gamma)
        assert den > gamma > 0
        u = num / den
        assert u <= (k * osc_c) / gamma
        spans.append(u)
    assert spans[0] < spans[1] < spans[2]
    checks += 1

    # Check 3: prop:old-implies-new gamma = eta^3 & uniform beta_0 criterion
    for eta in (Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)):
        g_new = eta ** 3
        assert 0 < g_new <= eta < 1
        u_lim = (3 * osc_c) / g_new
        for beta in (Fraction(4, 5), Fraction(19, 20), Fraction(99, 100)):
            u_b = (osc_c * (1 + beta + beta ** 2)) / (1 - (beta ** 3) * (1 - g_new))
            assert u_b < u_lim
    checks += 1

    payload = {
        "lam": str(lam),
        "lam_rev": str(lam_rev),
        "p0": str(p0),
        "span_9_10": str(spans[2]),
        "gamma_half_cubed": str(Fraction(1, 2) ** 3),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
