"""Exact zero-float verifier for arXiv:2612.11703 (Multivariate local Douglas formula on B^d)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def norm_sq(v: tuple[Fraction, ...]) -> Fraction:
    return sum(x * x for x in v)


def vec_sub(u: tuple[Fraction, ...], v: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    return tuple(a - b for a, b in zip(u, v))


def vec_scale(s: Fraction, v: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    return tuple(s * a for a in v)


def invariant_poisson(z: tuple[Fraction, ...], zeta: tuple[Fraction, ...]) -> Fraction:
    """Invariant Poisson kernel P(z, zeta) = (1 - ||z||^2) / ||z - zeta||^{2d} for ||zeta|| = 1."""
    d = len(z)
    nz = norm_sq(z)
    diff_sq = norm_sq(vec_sub(z, zeta))
    assert nz < 1
    assert norm_sq(zeta) == 1
    assert diff_sq > 0
    return (1 - nz) / (diff_sq ** d)


def invariant_phi(z: tuple[Fraction, ...], w: tuple[Fraction, ...]) -> Fraction:
    """Phi(z, w) = (1 - ||z||^2)*(1 - ||w||^2) / ||z - w||^2 appearing in multivariate Green identity."""
    diff_sq = norm_sq(vec_sub(z, w))
    assert diff_sq > 0
    return ((1 - norm_sq(z)) * (1 - norm_sq(w))) / diff_sq


def main() -> None:
    checks = 0
    results: dict[str, object] = {}

    # 1. Exact rational unit sphere points (Pythagorean pairs/triples) on dS for d = 2, 3
    sphere_pts_d2 = [
        (Fraction(1), Fraction(0)),
        (Fraction(0), Fraction(1)),
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(5, 13), Fraction(12, 13)),
        (Fraction(-8, 17), Fraction(15, 17)),
    ]
    sphere_pts_d3 = [
        (Fraction(2, 3), Fraction(2, 3), Fraction(1, 3)),
        (Fraction(2, 7), Fraction(3, 7), Fraction(6, 7)),
        (Fraction(1, 9), Fraction(4, 9), Fraction(8, 9)),
    ]
    for s in sphere_pts_d2 + sphere_pts_d3:
        assert norm_sq(s) == 1
        checks += 1

    # 2. Normal boundary Poisson ratio identity (eq:Poisson-normal):
    # P(r*zeta, eta) / (1 - r) = (1 + r) / ||r*zeta - eta||^{2d} -> 2 / ||zeta - eta||^{2d} as r -> 1^-
    zeta2 = sphere_pts_d2[0]
    eta2 = sphere_pts_d2[2]
    assert zeta2 != eta2
    limit_val = Fraction(2) / (norm_sq(vec_sub(zeta2, eta2)) ** 2)
    prev_err: Fraction | None = None
    for k in range(3, 9):
        r = Fraction(1) - Fraction(1, 2 ** k)
        ratio = invariant_poisson(vec_scale(r, zeta2), eta2) / (1 - r)
        # Verify exact algebraic identity P(r*zeta, eta)/(1-r) == (1 + r) / ||r*zeta - eta||^{2d}
        rhs = (1 + r) / (norm_sq(vec_sub(vec_scale(r, zeta2), eta2)) ** 2)
        assert ratio == rhs
        err = abs(ratio - limit_val)
        if prev_err is not None:
            assert err < prev_err
        prev_err = err
        checks += 1
    results["poisson_limit_d2"] = str(limit_val)

    # Same normal boundary ratio for d = 3
    zeta3 = sphere_pts_d3[0]
    eta3 = sphere_pts_d3[1]
    limit_d3 = Fraction(2) / (norm_sq(vec_sub(zeta3, eta3)) ** 3)
    for k in range(4, 8):
        r = Fraction(1) - Fraction(1, 2 ** k)
        ratio3 = invariant_poisson(vec_scale(r, zeta3), eta3) / (1 - r)
        rhs3 = (1 + r) / (norm_sq(vec_sub(vec_scale(r, zeta3), eta3)) ** 3)
        assert ratio3 == rhs3
        assert abs(ratio3 - limit_d3) > 0
        checks += 1
    results["poisson_limit_d3"] = str(limit_d3)

    # 3. Verify Green-kernel symmetry and positivity of Phi(z, w) inside B^d:
    z3 = (Fraction(1, 3), Fraction(1, 4), Fraction(1, 5))
    w3 = (Fraction(-1, 4), Fraction(1, 3), Fraction(1, 6))
    assert norm_sq(z3) < 1 and norm_sq(w3) < 1
    phi_zw = invariant_phi(z3, w3)
    phi_wz = invariant_phi(w3, z3)
    assert phi_zw == phi_wz > 0
    # Also check 1 - ||z||^2 * ||w||^2 - ... Cauchy-Schwarz positivity inside unit ball:
    # ||z - w||^2 + (1 - ||z||^2)(1 - ||w||^2) = ||z||^2 ||w||^2 - 2<z,w> + 1 >= (1 - ||z||||w||)^2 > 0
    denom_id = norm_sq(vec_sub(z3, w3)) + (1 - norm_sq(z3)) * (1 - norm_sq(w3))
    dot_zw = sum(a * b for a, b in zip(z3, w3))
    assert denom_id == 1 - 2 * dot_zw + norm_sq(z3) * norm_sq(w3)
    assert denom_id > 0
    # Wait: that exact identity implies Phi(z, w) = (1 - ||z||^2)(1 - ||w||^2)/||z-w||^2 < denom_id / ||z-w||^2,
    # and the invariant pseudo-hyperbolic distance squared is ||z-w||^2 / (1 - 2<z,w> + ||z||^2||w||^2) < 1!
    pseudo_hyp_sq = norm_sq(vec_sub(z3, w3)) / denom_id
    assert 0 < pseudo_hyp_sq < 1
    checks += 2
    results["pseudo_hyperbolic_sq_d3"] = str(pseudo_hyp_sq)

    # 4. Joint completely hyperexpansive / joint 2-isometry condition (thm:m exp):
    # Forward differences on B_n = E[||M_z^n f||^2]:
    # For boundary measure supp(mu) subset dB^d, joint isometric shift has ||M_z^n f||^2 = a + b*n (linear in n!),
    # so Delta^1 = b >= 0, Delta^2 = 0 (exact joint 2-isometry!), whereas interior mass has Delta^2 <= 0?
    # Recall: completely hyperexpansive d-tuple satisfies (-1)^m Delta^m_n ||T^alpha x||^2 <= 0 for m >= 1
    # i.e. Delta^1 >= 0, Delta^2 <= 0, Delta^3 >= 0 (alternating signs; discrete Bernstein / Pick property)!
    # Explicit exact completely hyperexpansive sequence b_n = c_0 + sum_{j} w_j * (1 - r_j^n) / (1 - r_j)
    # Wait: when r -> 1^-, (1 - r^n)/(1 - r) -> n (linear)! For r in (0, 1), Delta^1 b_n = r^n >= 0,
    # Delta^2 b_n = r^{n+1} - r^n = -(1 - r) r^n <= 0, Delta^3 b_n = (1 - r)^2 r^n >= 0!
    c0 = Fraction(3, 2)
    r_interior = Fraction(1, 3)
    seq_int = [c0 + (1 - r_interior ** n) / (1 - r_interior) for n in range(7)]
    d1 = [seq_int[n + 1] - seq_int[n] for n in range(6)]
    d2 = [d1[n + 1] - d1[n] for n in range(5)]
    d3 = [d2[n + 1] - d2[n] for n in range(4)]
    assert all(x >= 0 for x in d1)
    assert all(x <= 0 for x in d2)
    assert all(x >= 0 for x in d3)
    # Boundary measure limit r = 1: exact affine sequence b_n = c0 + b*n gives Delta^2 = 0 (2-isometry!)
    seq_bdry = [c0 + Fraction(5, 4) * n for n in range(7)]
    bd1 = [seq_bdry[n + 1] - seq_bdry[n] for n in range(6)]
    bd2 = [bd1[n + 1] - bd1[n] for n in range(5)]
    assert all(x == Fraction(5, 4) for x in bd1)
    assert all(x == 0 for x in bd2)
    checks += 2

    cert_payload = json.dumps(results, sort_keys=True)
    cert_sha = hashlib.sha256(cert_payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
