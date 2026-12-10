"""Exact rational verifier for unit-director harmonic tension splitting |Delta d|^2 = |Delta d + |grad d|^2 d|^2 + |grad d|^4 eq:tension-split, Ericksen-Leslie work cancellation eq:model, and Lame viscosity ellipticity (arXiv:2612.09465)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot(a: list[Fraction], b: list[Fraction]) -> Fraction:
    return sum(x * y for x, y in zip(a, b))


def norm2(a: list[Fraction]) -> Fraction:
    return dot(a, a)


def main() -> None:
    checks = 0

    # Check 1: eq:tension-split exact 3D unit-director orthogonal decomposition
    # Take Pythagorean unit directors d in Q^3 with |d|^2 == 1, arbitrary tangential vector w perp d, and grad^2 = g2 >= 0
    # Wait: Laplace identity Delta(|d|^2)/2 = <Delta d, d> + |grad d|^2 = 0 => Delta d = w - |grad d|^2 d with <w, d> = 0!
    d_vecs = [
        [Fraction(3, 5), Fraction(4, 5), Fraction(0)],
        [Fraction(2, 7), Fraction(3, 7), Fraction(6, 7)],
        [Fraction(1, 9), Fraction(4, 9), Fraction(8, 9)],
    ]
    raw_vecs = [
        [Fraction(2), Fraction(-1), Fraction(3)],
        [Fraction(-3), Fraction(5), Fraction(1)],
        [Fraction(1), Fraction(-4), Fraction(2)],
    ]
    g2_vals = [Fraction(5, 4), Fraction(9, 2), Fraction(3, 7)]
    splits = []
    for d, r_vec, g2 in zip(d_vecs, raw_vecs, g2_vals):
        assert norm2(d) == 1
        # Project r_vec onto tangent plane d^perp: w = r - <r, d>*d satisfies <w, d> == 0:
        proj = dot(r_vec, d)
        w = [r_vec[i] - proj * d[i] for i in range(3)]
        assert dot(w, d) == 0
        # Harmonic tension Delta d = w - g2 * d => Delta d + g2 * d == w!
        Delta_d = [w[i] - g2 * d[i] for i in range(3)]
        assert dot(Delta_d, d) == -g2
        tension = [Delta_d[i] + g2 * d[i] for i in range(3)]
        assert tension == w
        assert norm2(Delta_d) == norm2(tension) + g2 * g2
        splits.append(norm2(Delta_d))
    checks += 1

    # Check 2: eq:model Ericksen-Leslie transport-tension energy coupling cancellation
    # For |d| = 1, 0 = (1/2) u.grad(|d|^2) => <d, (u.grad) d> = 0!
    # Therefore <(Delta d + |grad d|^2 d), (u.grad) d> == <Delta d, (u.grad) d>,
    # cancelling -<(grad d . Delta d), u> identically in energy balance!
    d = d_vecs[0]
    w_perp = [raw_vecs[0][i] - dot(raw_vecs[0], d) * d[i] for i in range(3)]
    Delta_d = [w_perp[i] - g2_vals[0] * d[i] for i in range(3)]
    # Orthogonal matrix columns (grad_k d) perp d: construct from tangent basis vectors {e1', e2'}
    t1 = [Fraction(-4, 5), Fraction(3, 5), Fraction(0)]
    t2 = [Fraction(0), Fraction(0), Fraction(1)]
    assert dot(t1, d) == 0 and dot(t2, d) == 0
    grad_d = [
        [t1[0] + Fraction(1, 2) * t2[0], t1[1] + Fraction(1, 2) * t2[1], t1[2] + Fraction(1, 2) * t2[2]],
        [Fraction(2) * t1[0] - t2[0], Fraction(2) * t1[1] - t2[1], Fraction(2) * t1[2] - t2[2]],
        [-t1[0] + Fraction(3) * t2[0], -t1[1] + Fraction(3) * t2[1], -t1[2] + Fraction(3) * t2[2]],
    ]
    for col in grad_d:
        assert dot(col, d) == 0
    u_vel = [Fraction(3), Fraction(-1), Fraction(2)]
    u_dot_grad_d = [sum(u_vel[k] * grad_d[k][j] for k in range(3)) for j in range(3)]
    assert dot(u_dot_grad_d, d) == 0
    momentum_work = -sum(u_vel[k] * dot(grad_d[k], Delta_d) for k in range(3))
    tension_work = dot([Delta_d[j] + g2_vals[0] * d[j] for j in range(3)], u_dot_grad_d)
    assert momentum_work + tension_work == 0
    checks += 1

    # Check 3: Compressible Lame viscosity ellipticity mu |grad u|^2 + (mu + lam) (div u)^2 >= 0
    # Under physical Stokes condition mu > 0 and 2*mu + 3*lam >= 0 => mu + lam >= (1/3)*mu > 0:
    mu = Fraction(3, 2)
    lam = Fraction(-1, 2)  # 2*(3/2) + 3*(-1/2) = 3 - 3/2 = 3/2 > 0, mu + lam = 1 > 0
    assert mu > 0 and 2 * mu + 3 * lam >= 0 and mu + lam >= 0
    grad_u = [
        [Fraction(2), Fraction(-1), Fraction(1, 2)],
        [Fraction(1, 3), Fraction(-1), Fraction(4)],
        [Fraction(-2), Fraction(1, 2), Fraction(1)],
    ]
    frob2 = sum(grad_u[i][j] ** 2 for i in range(3) for j in range(3))
    div_u = grad_u[0][0] + grad_u[1][1] + grad_u[2][2]
    dissip = mu * frob2 + (mu + lam) * (div_u ** 2)
    assert dissip > 0
    checks += 1

    payload = {
        "split_0": str(splits[0]),
        "split_1": str(splits[1]),
        "dissip": str(dissip),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
