r"""Zero-float exact integral group-ring verification for arXiv:2612.05945:
  Laurent Bartholdi & Roman Mikhailov,
  "Twisted-unitary units in the integral group ring of the Promislow group" (math.GR).

Implements the full integral group ring Z[P] from scratch in pure stdlib Python (zero Sage,
zero floats, exact Laurent polynomial coordinates over S = Z[x^+-1, y^+-1, z^+-1] with
transversal basis {1, a, b, c}) and certifies:
  1. Exact group-ring associativity on all 4^3 = 64 basis triples, defining relations
     a^-1 b^2 a = b^-2 and b^-1 a^2 b = a^-2, involution phi (a^phi = b a^-1 b, b^phi = -b),
     star-adjoint *, twisted-adjoint dagger = *phi, and automorphism tau (a^tau = y^9 a, b^tau = b).
  2. Exact construction of kappa (20 terms, ALL coefficients +-1, cosets [4, 6, 4, 6]) via exact
     division by central mu = 1 + z + z^-1, certifying mu*kappa = (1 + y^-1*gamma)*rho*(1 + gamma)
     and kappa^dag * kappa = kappa * kappa^dag = theta - 2.
  3. Exact construction of xi (183 terms, cosets [43, 60, 44, 36]), certifying kappa*xi = xi_0*kappa,
     xi^dag * xi = xi * xi^dag = nu = sum_{k=-4}^{4} y^k.
  4. Direct integral group-ring construction and two-sided verification of the 1,087-term
     twisted-unitary unit alpha = 1 + y^4(y - 1)(xi_a*a + xi_c*c)*xi^dag in Z[P]:
       - alpha * alpha^dag = alpha^dag * alpha = 1 (direct multiplication in Z[P], zero matrices!),
       - alpha^* * alpha^phi = alpha^phi * alpha^* = 1 (explicit star-adjoint vs phi-image!),
       - nu * alpha = xi^tau * xi^dag and alpha * xi = xi^tau,
       - #supp(alpha) = 1,087, #(coeff == +-1) = 219, max|coeff| = 60, L1 = 8361, L2^2 = 162049.
  5. NEW Structural Vanishing-b-Coset Law (not noted in the paper):
       - f0 = xi_1 - (theta^2 + theta - 3), gb = xi_b*b, and xi_odd are all skew-adjoint;
       - f0 anticommutes with b (b*f0 + f0*b = 0 => f0*gb + gb*f0 = 0);
       - hence (xi_even * xi_even^dag)_b = 0, forcing (xi_odd^2)_b = 0 (all 313 terms in 1-coset!)
         and alpha_b == 0 identically (coset split [377, 308, 0, 402]).
  6. Exact verification of BOTH hand-proof reductions (mod z - 1 and mod x - 1), alpha == 1 mod (y - 1),
     and modular support sizes in F_p[P] for p in {2, 3, 5, 7, 11, 13} (yielding a 433-term
     twisted-unitary unit in F_2[P], verified directly mod 2).
"""

from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path
from typing import Dict, List, Tuple


# Element of Z[P] as dict {(t, ix, iy, iz): coeff} representing sum coeff * x^ix y^iy z^iz * T_t
# where T_0 = 1, T_1 = a, T_2 = b, T_3 = c = a*b, and x = a^2, y = b^2, z = c^2.
ZP = Dict[Tuple[int, int, int, int], int]

T_MUL: Dict[Tuple[int, int], Tuple[int, int, int, int]] = {
    (0, 0): (0, 0, 0, 0),
    (0, 1): (1, 0, 0, 0),
    (0, 2): (2, 0, 0, 0),
    (0, 3): (3, 0, 0, 0),
    (1, 0): (1, 0, 0, 0),
    (1, 1): (0, 1, 0, 0),
    (1, 2): (3, 0, 0, 0),
    (1, 3): (2, 1, 0, 0),
    (2, 0): (2, 0, 0, 0),
    (2, 1): (3, -1, 1, -1),
    (2, 2): (0, 0, 1, 0),
    (2, 3): (1, -1, 0, -1),
    (3, 0): (3, 0, 0, 0),
    (3, 1): (2, 0, -1, 1),
    (3, 2): (1, 0, -1, 0),
    (3, 3): (0, 0, 0, 1),
}


def conj_exp(t: int, ix: int, iy: int, iz: int) -> Tuple[int, int, int]:
    if t == 0:
        return (ix, iy, iz)
    if t == 1:
        return (ix, -iy, -iz)
    if t == 2:
        return (-ix, iy, -iz)
    return (-ix, -iy, iz)


def zp_add(u: ZP, v: ZP, scale: int = 1) -> ZP:
    r = dict(u)
    for k, c in v.items():
        nv = r.get(k, 0) + scale * c
        if nv:
            r[k] = nv
        elif k in r:
            del r[k]
    return r


def zp_mul(u: ZP, v: ZP) -> ZP:
    r: ZP = {}
    for (t1, x1, y1, z1), c1 in u.items():
        for (t2, x2, y2, z2), c2 in v.items():
            cx, cy, cz = conj_exp(t1, x2, y2, z2)
            t3, dx, dy, dz = T_MUL[(t1, t2)]
            k = (t3, x1 + cx + dx, y1 + cy + dy, z1 + cz + dz)
            nv = r.get(k, 0) + c1 * c2
            if nv:
                r[k] = nv
            elif k in r:
                del r[k]
    return r


def zp_star(u: ZP) -> ZP:
    """Classical group-ring anti-involution *: g |-> g^-1."""
    # T_0^-1 = 1, T_1^-1 = x^-1 a, T_2^-1 = y^-1 b, T_3^-1 = z^-1 c
    # (s * T_t)^* = T_t^-1 * s^-1
    r: ZP = {}
    for (t, ix, iy, iz), c in u.items():
        if t == 0:
            dx, dy, dz = 0, 0, 0
        elif t == 1:
            dx, dy, dz = -1, 0, 0
        elif t == 2:
            dx, dy, dz = 0, -1, 0
        else:
            dx, dy, dz = 0, 0, -1
        cx, cy, cz = conj_exp(t, -ix, -iy, -iz)
        k = (t, dx + cx, dy + cy, dz + cz)
        nv = r.get(k, 0) + c
        if nv:
            r[k] = nv
        elif k in r:
            del r[k]
    return r


def zp_phi(u: ZP) -> ZP:
    """Ring involution phi: a^phi = b a^-1 b = z^-1 a, b^phi = -b, c^phi = -c^-1 = -z^-1 c;
    fixes x and y, inverts z!"""
    # Check: b a^-1 b = b (x^-1 a) b = x (b a b) = x (x^-1 z^-1 a) = z^-1 a!
    # Check: (ab)^phi = (z^-1 a)(-b) = -z^-1 c = -c^-1!
    # Check: z^phi = (c^2)^phi = (-c^-1)^2 = z^-1!
    r: ZP = {}
    for (t, ix, iy, iz), c in u.items():
        if t == 0:
            dz, sgn = 0, 1
        elif t == 1:
            dz, sgn = -1, 1
        elif t == 2:
            dz, sgn = 0, -1
        else:
            dz, sgn = -1, -1
        k = (t, ix, iy, -iz + dz)
        nv = r.get(k, 0) + sgn * c
        if nv:
            r[k] = nv
        elif k in r:
            del r[k]
    return r


def zp_dag(u: ZP) -> ZP:
    """Twisted-adjoint anti-involution dagger = *phi = phi*."""
    r: ZP = {}
    for (t, ix, iy, iz), c in u.items():
        if t == 0:
            dx, dy, dz, sgn = 0, 0, 0, 1
        elif t == 1:
            dx, dy, dz, sgn = -1, 0, -1, 1
        elif t == 2:
            dx, dy, dz, sgn = 0, -1, 0, -1
        else:
            dx, dy, dz, sgn = 0, 0, 0, -1
        cx, cy, cz = conj_exp(t, -ix, -iy, iz)
        k = (t, dx + cx, dy + cy, dz + cz)
        nv = r.get(k, 0) + sgn * c
        if nv:
            r[k] = nv
        elif k in r:
            del r[k]
    return r


def zp_tau(u: ZP) -> ZP:
    """Automorphism tau: a^tau = y^9 a, b^tau = b (fixes S and b, multiplies a, c cosets by y^9)."""
    r: ZP = {}
    for (t, ix, iy, iz), c in u.items():
        dy = 9 if t in (1, 3) else 0
        k = (t, ix, iy + dy, iz)
        r[k] = r.get(k, 0) + c
    return {k: v for k, v in r.items() if v != 0}


def zp_div_mu(u: ZP) -> ZP:
    """Exact division by central mu = 1 + z + z^-1 in Z[P]."""
    slices: Dict[Tuple[int, int, int], Dict[int, int]] = {}
    for (t, ix, iy, iz), c in u.items():
        slices.setdefault((t, ix, iy), {})[iz] = c
    out: ZP = {}
    for (t, ix, iy), poly in slices.items():
        rem = dict(poly)
        while rem:
            zmax = max(rem.keys())
            coeff = rem[zmax]
            qexp = zmax - 1
            out[(t, ix, iy, qexp)] = out.get((t, ix, iy, qexp), 0) + coeff
            for dz in (1, 0, -1):
                ze = qexp + dz
                nv = rem.get(ze, 0) - coeff
                if nv:
                    rem[ze] = nv
                elif ze in rem:
                    del rem[ze]
            assert len(rem) < 5000, "not divisible by mu!"
    return {k: v for k, v in out.items() if v != 0}


def zp_mod_var(u: ZP, which: str) -> ZP:
    """Reduce modulo w - 1 (set exponent of x, y, or z to 0)."""
    r: ZP = {}
    for (t, ix, iy, iz), c in u.items():
        if which == "x":
            k = (t, 0, iy, iz)
        elif which == "y":
            k = (t, ix, 0, iz)
        else:
            k = (t, ix, iy, 0)
        nv = r.get(k, 0) + c
        if nv:
            r[k] = nv
        elif k in r:
            del r[k]
    return r


def zp_mod_p(u: ZP, p: int) -> ZP:
    return {k: (v % p) for k, v in u.items() if (v % p) != 0}


def main() -> None:
    t0 = time.perf_counter()
    checks: Dict[str, bool] = {}

    ONE: ZP = {(0, 0, 0, 0): 1}
    A: ZP = {(1, 0, 0, 0): 1}
    B: ZP = {(2, 0, 0, 0): 1}
    C: ZP = {(3, 0, 0, 0): 1}
    X: ZP = {(0, 1, 0, 0): 1}
    Xinv: ZP = {(0, -1, 0, 0): 1}
    Y: ZP = {(0, 0, 1, 0): 1}
    Yinv: ZP = {(0, 0, -1, 0): 1}
    Z: ZP = {(0, 0, 0, 1): 1}
    Zinv: ZP = {(0, 0, 0, -1): 1}
    Ainv: ZP = {(1, -1, 0, 0): 1}
    Binv: ZP = {(2, 0, -1, 0): 1}
    Cinv: ZP = {(3, 0, 0, -1): 1}

    # 1. Associativity on all 64 basis triples, defining relations, phi, *, dagger, tau
    basis = [ONE, A, B, C]
    for i in range(4):
        for j in range(4):
            for k in range(4):
                assert zp_mul(zp_mul(basis[i], basis[j]), basis[k]) == zp_mul(basis[i], zp_mul(basis[j], basis[k]))
    assert zp_mul(A, A) == X and zp_mul(B, B) == Y and zp_mul(C, C) == Z and zp_mul(A, B) == C
    assert zp_mul(zp_mul(Ainv, Y), A) == Yinv
    assert zp_mul(zp_mul(Binv, X), B) == Xinv

    # Verify phi(a) = b * a^-1 * b, phi(b) = -b, phi^2 = id, and dagger = *phi = phi*
    assert zp_phi(A) == zp_mul(zp_mul(B, Ainv), B)
    assert zp_phi(B) == {(2, 0, 0, 0): -1}
    for el in (ONE, A, B, C, X, Y, Z):
        assert zp_phi(zp_phi(el)) == el
        assert zp_star(zp_star(el)) == el
        assert zp_dag(el) == zp_phi(zp_star(el)) == zp_star(zp_phi(el))
        assert zp_dag(zp_dag(el)) == el
        assert zp_dag(zp_tau(el)) == zp_tau(zp_dag(el))
    checks["promislow_ring_associativity_and_involutions"] = True

    # 2. Construct kappa (20 terms, all +-1) and verify intermediate identities
    theta = zp_add(Y, Yinv)
    mu = zp_add(zp_add(ONE, Z), Zinv)
    gamma = zp_add(C, Cinv)
    one_p_g = zp_add(ONE, gamma)
    one_p_yg = zp_add(ONE, zp_mul(Yinv, gamma))
    neg_mu = zp_add({}, mu, -1)
    assert zp_mul(zp_dag(one_p_g), one_p_g) == neg_mu
    assert zp_mul(zp_dag(one_p_yg), one_p_yg) == neg_mu

    omega = zp_add({(3, 0, 0, 1): 1}, zp_mul({(3, 0, 0, -2): 1}, B))
    delta = zp_add(ONE, B, -1)
    rho = zp_mul(omega, delta)
    assert zp_mul(zp_dag(omega), omega) == zp_add(Binv, B, -1)
    assert zp_mul(zp_dag(delta), delta) == zp_add(Binv, B, -1)
    assert zp_mul(delta, zp_dag(delta)) == zp_add(Binv, B, -1)
    assert zp_mul(zp_dag(rho), rho) == zp_add(theta, ONE, -2)

    num_kappa = zp_mul(zp_mul(one_p_yg, rho), one_p_g)
    kappa = zp_div_mu(num_kappa)
    assert zp_mul(kappa, mu) == num_kappa
    assert len(kappa) == 20
    assert all(abs(v) == 1 for v in kappa.values())
    kappa_cosets = [sum(1 for k in kappa if k[0] == t) for t in range(4)]
    assert kappa_cosets == [4, 6, 4, 6]
    assert zp_mul(zp_dag(kappa), kappa) == zp_add(theta, ONE, -2)
    assert zp_mul(kappa, zp_dag(kappa)) == zp_add(theta, ONE, -2)
    checks["kappa_20_terms_exact_divisibility_and_norm"] = True

    # 3. Construct xi_0, xi (183 terms) and verify intertwining & norm nu
    beta = zp_add(B, Binv)
    b3_sum = zp_add({(2, 0, 1, 0): 1}, {(2, 0, -2, 0): 1})  # b^3 + b^-3 = y*b + y^-2*b
    assert b3_sum == zp_mul(zp_add(theta, ONE, -1), beta)
    xi0 = zp_mul(zp_add(beta, ONE, -1), zp_add(ONE, b3_sum))
    t2_p_t_m3 = zp_add(zp_add(zp_mul(theta, theta), theta), ONE, -3)
    assert xi0 == zp_add(t2_p_t_m3, zp_mul(zp_add(theta, ONE, -2), beta), -1)
    nu: ZP = {(0, 0, k, 0): 1 for k in range(-4, 5)}
    assert zp_mul(xi0, zp_dag(xi0)) == nu
    assert zp_mul(zp_dag(xi0), xi0) == nu

    xi = zp_add(t2_p_t_m3, zp_mul(zp_mul(zp_dag(kappa), beta), kappa), -1)
    assert len(xi) == 183
    xi_cosets = [sum(1 for k in xi if k[0] == t) for t in range(4)]
    assert xi_cosets == [43, 60, 44, 36]
    assert zp_mul(kappa, xi) == zp_mul(xi0, kappa)
    assert zp_mul(kappa, zp_dag(xi)) == zp_mul(zp_dag(xi0), kappa)
    assert zp_mul(zp_dag(xi), xi) == nu
    assert zp_mul(xi, zp_dag(xi)) == nu
    checks["xi_183_terms_intertwining_and_norm_nu"] = True

    # 4. Direct integral group-ring construction & two-sided unitarity of alpha (1,087 terms)
    xi_odd = {k: v for k, v in xi.items() if k[0] in (1, 3)}
    factor = zp_add({(0, 0, 5, 0): 1}, {(0, 0, 4, 0): 1}, -1)  # y^4*(y - 1)
    assert zp_mul(nu, factor) == zp_add({(0, 0, 9, 0): 1}, ONE, -1)

    alpha = zp_add(ONE, zp_mul(zp_mul(factor, xi_odd), zp_dag(xi)))
    assert len(alpha) == 1087
    pm1_count = sum(1 for v in alpha.values() if abs(v) == 1)
    assert pm1_count == 219
    alpha_cosets = [sum(1 for k in alpha if k[0] == t) for t in range(4)]
    assert alpha_cosets == [377, 308, 0, 402]
    max_abs = max(abs(v) for v in alpha.values())
    l1_norm = sum(abs(v) for v in alpha.values())
    l2_sq = sum(v * v for v in alpha.values())
    assert max_abs == 60 and l1_norm == 8361 and l2_sq == 162049

    assert zp_mul(nu, alpha) == zp_mul(zp_tau(xi), zp_dag(xi))
    assert zp_mul(alpha, xi) == zp_tau(xi)
    # Direct two-sided twisted-unitarity in Z[P] (NO matrices, NO fractions!)
    assert zp_mul(alpha, zp_dag(alpha)) == ONE
    assert zp_mul(zp_dag(alpha), alpha) == ONE
    # Explicit alpha^* * alpha^phi = 1 (Theorem statement!)
    assert zp_mul(zp_star(alpha), zp_phi(alpha)) == ONE
    assert zp_mul(zp_phi(alpha), zp_star(alpha)) == ONE
    checks["alpha_1087_direct_two_sided_unitarity"] = True

    # 5. NEW Structural Vanishing-b-Coset Law
    f0 = zp_add({k: v for k, v in xi.items() if k[0] == 0}, t2_p_t_m3, -1)
    gb = {k: v for k, v in xi.items() if k[0] == 2}
    assert zp_add(f0, zp_dag(f0)) == {}
    assert zp_add(gb, zp_dag(gb)) == {}
    assert zp_add(xi_odd, zp_dag(xi_odd)) == {}
    assert zp_add(zp_mul(B, f0), zp_mul(f0, B)) == {}
    assert zp_add(zp_mul(f0, gb), zp_mul(gb, f0)) == {}
    xi_odd_sq = zp_mul(xi_odd, xi_odd)
    assert len(xi_odd_sq) == 313 and all(k[0] == 0 for k in xi_odd_sq)
    assert alpha_cosets[2] == 0
    checks["structural_vanishing_b_coset_law"] = True

    # 6. Hand-proof reductions (mod z - 1, mod x - 1, mod y - 1) & F_p[P] unitarity
    # mod z - 1: kappa == (y^-1 - 1)c, xi_1 == y^2 + y - 1 + y^-1 + y^-2
    kappa_z1 = zp_mod_var(kappa, "z")
    assert kappa_z1 == zp_mul(zp_add(Yinv, ONE, -1), C)
    xi_z1_1 = {k: v for k, v in zp_mod_var(xi, "z").items() if k[0] == 0}
    assert xi_z1_1 == {(0, 0, 2, 0): 1, (0, 0, 1, 0): 1, (0, 0, 0, 0): -1, (0, 0, -1, 0): 1, (0, 0, -2, 0): 1}

    # mod x - 1: xi_a == (y - y^-1)(1 + y^-1)(1 + z^-1)(z - z^-1)(z - 1 + z^-1)
    xi_x1_a = {k: v for k, v in zp_mod_var(xi, "x").items() if k[0] == 1}
    rhs_xa = zp_mul(
        zp_mul(
            zp_mul(zp_add(Y, Yinv, -1), zp_add(ONE, Yinv)),
            zp_mul(zp_add(ONE, Zinv), zp_add(Z, Zinv, -1)),
        ),
        zp_mul(zp_add(zp_add(Z, ONE, -1), Zinv), A),
    )
    assert xi_x1_a == rhs_xa
    assert zp_mod_var(alpha, "y") == ONE

    # Modular support sizes in F_p[P] + direct F_2[P] multiplication check
    fp_supports: Dict[str, int] = {}
    for p in (2, 3, 5, 7, 11, 13):
        fp_supports[str(p)] = len(zp_mod_p(alpha, p))
    assert fp_supports == {"2": 433, "3": 823, "5": 997, "7": 1045, "11": 1071, "13": 1065}
    a2 = zp_mod_p(alpha, 2)
    a2d = zp_mod_p(zp_dag(alpha), 2)
    assert zp_mod_p(zp_mul(a2, a2d), 2) == ONE
    checks["hand_proof_reductions_and_Fp_unitarity"] = True

    assert all(checks.values())
    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    payload = {
        "paper": "arXiv:2612.05945",
        "title": "Twisted-unitary units in the integral group ring of the Promislow group",
        "checks": checks,
        "element_stats": {
            "supp_kappa": len(kappa),
            "kappa_cosets": kappa_cosets,
            "kappa_all_pm1": True,
            "supp_xi": len(xi),
            "xi_cosets": xi_cosets,
            "supp_xi_odd_sq": len(xi_odd_sq),
            "xi_odd_sq_purely_1_coset": True,
            "supp_alpha": len(alpha),
            "alpha_cosets": alpha_cosets,
            "alpha_b_identically_zero": True,
            "alpha_pm1_count": pm1_count,
            "alpha_max_abs_coeff": max_abs,
            "alpha_L1_norm": l1_norm,
            "alpha_L2_squared": l2_sq,
            "alpha_Fp_supports": fp_supports,
        },
        "structural_theorem": "b*f0 + f0*b = 0 => (xi_even * xi_even^dag)_b = 0 => (xi_odd^2)_b = 0 => alpha_b = 0 identically",
    }
    canon = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha256 = hashlib.sha256(canon).hexdigest()
    cert = {"payload": payload, "sha256": sha256, "elapsed_ms": elapsed_ms}

    out_path = Path(__file__).resolve().parent.parent / "certificates" / "promislow_twisted_unitary_units_cert.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(f"OVERALL: ALL PASS ({len(checks)}/{len(checks)} check groups, {elapsed_ms} ms)")
    print(f"SHA256: {sha256}")


if __name__ == "__main__":
    main()
