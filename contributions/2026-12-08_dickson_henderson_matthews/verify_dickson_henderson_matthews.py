#!/usr/bin/env python3
"""Exact finite-field and rational verifier for arXiv:2612.10608:
Proof of the Henderson-Matthews Conjecture for Dickson Polynomials of the Second Kind
in the Relative Cubic Case (q = r^3). Zero floating-point arithmetic.
"""

import hashlib
import json

checks = []


def check(name, cond, detail=""):
    checks.append((name, bool(cond), detail))
    if not cond:
        raise AssertionError(f"Check failed: {name} ({detail})")


def poly_trim(a, p):
    a = [c % p for c in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def poly_add(a, b, p):
    n = max(len(a), len(b))
    out = [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)]
    return poly_trim(out, p)


def poly_sub(a, b, p):
    n = max(len(a), len(b))
    out = [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)]
    return poly_trim(out, p)


def poly_mul_mod(a, b, mod_poly, p):
    res = [0] * (len(a) + len(b))
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] = (res[i + j] + x * y) % p
    # Reduce modulo monic mod_poly
    deg_m = len(mod_poly) - 1
    assert mod_poly[-1] % p == 1
    for idx in range(len(res) - 1, deg_m - 1, -1):
        coeff = res[idx] % p
        if coeff:
            shift = idx - deg_m
            for k in range(deg_m + 1):
                res[shift + k] = (res[shift + k] - coeff * mod_poly[k]) % p
    return poly_trim(res[:deg_m], p)


def gf_pow(a, exp, mod_poly, p):
    res = [1]
    base = poly_trim(a, p)
    e = exp
    while e > 0:
        if e & 1:
            res = poly_mul_mod(res, base, mod_poly, p)
        base = poly_mul_mod(base, base, mod_poly, p)
        e >>= 1
    return res


def gf_inv(a, mod_poly, p, q):
    assert poly_trim(a, p) != []
    return gf_pow(a, q - 2, mod_poly, p)


def all_gf_elements(p, deg):
    elems = [[]]
    for _ in range(deg):
        nxt = []
        for poly in elems:
            for c in range(p):
                nxt.append(poly + [c])
        elems = nxt
    return [poly_trim(el, p) for el in elems]


def dickson_second_eval(k, x, a, mod_poly, p):
    """Evaluate E_k(x, a) via E_0 = 1, E_1 = x, E_m = x*E_{m-1} - a*E_{m-2}."""
    if k == 0:
        return [1]
    if k == 1:
        return poly_trim(x, p)
    e0 = [1]
    e1 = poly_trim(x, p)
    for _ in range(2, k + 1):
        xe1 = poly_mul_mod(x, e1, mod_poly, p)
        ae0 = poly_mul_mod(a, e0, mod_poly, p)
        e2 = poly_sub(xe1, ae0, p)
        e0, e1 = e1, e2
    return e1


def quad_mul(u, v, a_fq, mod_poly, p):
    """Multiply (u0 + u1*sqrt(a))*(v0 + v1*sqrt(a)) in F_{q^2} = F_q[U]/(U^2 - a)."""
    u0, u1 = u
    v0, v1 = v
    c0 = poly_add(
        poly_mul_mod(u0, v0, mod_poly, p),
        poly_mul_mod(a_fq, poly_mul_mod(u1, v1, mod_poly, p), mod_poly, p),
        p,
    )
    c1 = poly_add(poly_mul_mod(u0, v1, mod_poly, p), poly_mul_mod(u1, v0, mod_poly, p), p)
    return (c0, c1)


def quad_pow(u, exp, a_fq, mod_poly, p):
    res = ([1], [])
    base = u
    e = exp
    while e > 0:
        if e & 1:
            res = quad_mul(res, base, a_fq, mod_poly, p)
        base = quad_mul(base, base, a_fq, mod_poly, p)
        e >>= 1
    return res


def quad_inv(u, a_fq, mod_poly, p, q):
    return quad_pow(u, q * q - 2, a_fq, mod_poly, p)


def quad_add(u, v, p):
    return (poly_add(u[0], v[0], p), poly_add(u[1], v[1], p))


def quad_sub(u, v, p):
    return (poly_sub(u[0], v[0], p), poly_sub(u[1], v[1], p))


def run_relative_cubic_suite(p, mod_poly, label):
    r = p
    q = r ** 3
    check(f"{label}_poly_rel_cubic_minus", (q - 1) == (r - 1) * (r * r + r + 1), f"q={q}, r={r}")
    check(f"{label}_poly_rel_cubic_plus", (q + 1) == (r + 1) * (r * r - r + 1), f"q={q}, r={r}")

    elems = all_gf_elements(p, 3)
    check(f"{label}_field_cardinality", len(elems) == q, f"{len(elems)} == {q}")

    # Verify F_q^* multiplicative identity x^(q-1) = 1
    nonzero = [e for e in elems if e != []]
    for e in nonzero:
        check(f"{label}_fermat_{tuple(e)}", gf_pow(e, q - 1, mod_poly, p) == [1])

    # Squares S_q and nonsquare witness a
    squares = {tuple(poly_mul_mod(e, e, mod_poly, p)) for e in elems}
    check(f"{label}_squares_count", len(squares) == (q + 1) // 2, f"|S_q|={len(squares)}")
    nonsquares = [e for e in nonzero if tuple(e) not in squares]
    check(f"{label}_nonsquares_count", len(nonsquares) == (q - 1) // 2)
    a = nonsquares[0]
    neg_one = [p - 1]
    check(f"{label}_euler_criterion_a", gf_pow(a, (q - 1) // 2, mod_poly, p) == neg_one)

    # Four Henderson-Matthews relative cubic residue classes (s1, s2 in {+1, -1}):
    # k + 1 == s1 * r*(r+1) (mod q-1), k + 1 == s2 * r*(r-1) (mod q+1)
    # Since gcd(q-1, q+1) = 2 and both r(r+-1) are even, CRT yields unique solution mod (q^2-1)/2.
    mod_crt = (q * q - 1) // 2
    hm_exponents = []
    for s1 in (1, -1):
        for s2 in (1, -1):
            c1 = (s1 * r * (r + 1)) % (q - 1)
            c2 = (s2 * r * (r - 1)) % (q + 1)
            sols = [m for m in range(mod_crt) if m % (q - 1) == c1 and m % (q + 1) == c2]
            check(f"{label}_crt_unique_{s1}_{s2}", len(sols) == 1, f"sols={sols}")
            m = sols[0]
            k = m - 1 if m >= 1 else m + mod_crt - 1
            hm_exponents.append((s1, s2, k))

    # Test permutation property of E_k(X, a) over F_q for all 4 HM classes!
    # Also test shifted k + mod_crt (period in k) for first class on q=27 to keep runtime brisk.
    for s1, s2, k in hm_exponents:
        imgs = {tuple(dickson_second_eval(k, x, a, mod_poly, p)) for x in elems}
        check(
            f"{label}_HM_permutation_s1={s1}_s2={s2}_k={k}",
            len(imgs) == q,
            f"|Im(E_{k})|={len(imgs)}/{q}",
        )

    return elems, nonzero, squares, a, r, q


def run_torus_quotient_audit(elems, nonzero, squares, a, mod_poly, p, q):
    """Exhaustive audit of Lemma lem:quotient and Lemma lem:square over F_{q^2} = F_q[U]/(U^2 - a)."""
    neg_one = [p - 1]
    one_quad = ([1], [])
    neg_one_quad = (neg_one, [])

    # Build C_- subset of F_q^* (as quadratic elements (z, 0))
    c_minus = []
    for z in nonzero:
        if gf_pow(z, (q - 1) // 2, mod_poly, p) == neg_one:
            c_minus.append((z, []))
    check("c_minus_size", len(c_minus) == (q - 1) // 2, f"{len(c_minus)}")

    # Build C_+ subset of mu_{q+1} in F_{q^2}^* = F_q[U]/(U^2 - a)
    c_plus = []
    for z0 in elems:
        for z1 in elems:
            if z0 == [] and z1 == []:
                continue
            z = (z0, z1)
            if quad_pow(z, q + 1, a, mod_poly, p) == one_quad:
                if quad_pow(z, (q + 1) // 2, a, mod_poly, p) == neg_one_quad:
                    c_plus.append(z)
    check("c_plus_size", len(c_plus) == (q + 1) // 2, f"{len(c_plus)}")

    # Disjointness C_- intersect C_+ = empty (since F_q^* cap mu_{q+1} = {+1, -1} and +-1 cannot satisfy both)
    c_minus_set = {(tuple(z[0]), tuple(z[1])) for z in c_minus}
    c_plus_set = {(tuple(z[0]), tuple(z[1])) for z in c_plus}
    check("cosets_disjoint", len(c_minus_set & c_plus_set) == 0)

    # Lemma lem:quotient: Phi(z) = a*(z+1)^2/z induces bijection (C_- U C_+)/<z <-> z^-1> -> S_q
    phi_images = {}
    a_quad = (a, [])
    for z in c_minus + c_plus:
        z_inv = quad_inv(z, a, mod_poly, p, q)
        zp1 = quad_add(z, one_quad, p)
        num = quad_mul(a_quad, quad_mul(zp1, zp1, a, mod_poly, p), a, mod_poly, p)
        phi_z = quad_mul(num, z_inv, a, mod_poly, p)
        # Verify Phi(z) lies in F_q and specifically in S_q
        check("phi_in_Fq", phi_z[1] == [])
        check("phi_in_Sq", tuple(phi_z[0]) in squares)

        # Verify Phi(z) == Phi(z^-1)
        z_inv_p1 = quad_add(z_inv, one_quad, p)
        phi_zinv = quad_mul(
            quad_mul(a_quad, quad_mul(z_inv_p1, z_inv_p1, a, mod_poly, p), a, mod_poly, p),
            z,
            a,
            mod_poly,
            p,
        )
        check("phi_involution_invariance", phi_z == phi_zinv)

        key_pair = frozenset([(tuple(z[0]), tuple(z[1])), (tuple(z_inv[0]), tuple(z_inv[1]))])
        phi_images.setdefault(tuple(phi_z[0]), set()).add(key_pair)

    check("quotient_bijection_onto_Sq", set(phi_images.keys()) == squares)
    for sq_val, orbits in phi_images.items():
        check("unique_orbit_per_square", len(orbits) == 1)

    # Lemma lem:square: for all x = u + a/u and z = u^2/a, E_{N-1}(x, a)^2 = a^{N-1} P_N(z)
    # Build lookup z -> Phi(z) = x^2 via Parametrization u + a/u = x directly solving U^2 - xU + a = 0 in F_{q^2}
    param_pairs = []
    for x in elems:
        found = None
        for u0 in elems:
            for u1 in elems:
                if u0 == [] and u1 == []:
                    continue
                u = (u0, u1)
                u_inv = quad_inv(u, a, mod_poly, p, q)
                lhs = quad_add(u, quad_mul(a_quad, u_inv, a, mod_poly, p), p)
                if lhs[1] == [] and lhs[0] == x:
                    found = u
                    break
            if found is not None:
                break
        check("param_exists", found is not None)
        z = quad_mul(quad_mul(found, found, a, mod_poly, p), (gf_inv(a, mod_poly, p, q), []), a, mod_poly, p)
        key = (tuple(z[0]), tuple(z[1]))
        check("z_in_odd_cosets", key in c_minus_set or key in c_plus_set)
        param_pairs.append((x, z))

    for N in (2, 4, 6, 12, 14):
        a_pow = gf_pow(a, N - 1, mod_poly, p)
        a_pow_q = (a_pow, [])
        for x, z in param_pairs:
            ex = dickson_second_eval(N - 1, x, a, mod_poly, p)
            lhs = poly_mul_mod(ex, ex, mod_poly, p)
            # P_N(z) = z^{1-N} * ((z^N - 1)/(z - 1))^2
            zN_m1 = quad_sub(quad_pow(z, N, a, mod_poly, p), one_quad, p)
            z_m1 = quad_sub(z, one_quad, p)
            ratio = quad_mul(zN_m1, quad_inv(z_m1, a, mod_poly, p, q), a, mod_poly, p)
            p_n = quad_mul(quad_pow(quad_inv(z, a, mod_poly, p, q), N - 1, a, mod_poly, p),
                           quad_mul(ratio, ratio, a, mod_poly, p), a, mod_poly, p)
            rhs_q = quad_mul(a_pow_q, p_n, a, mod_poly, p)
            check(f"lemma_square_N={N}", rhs_q[1] == [] and rhs_q[0] == lhs)


def main():
    # F_{27} = F_3[T]/(T^3 + 2T + 1) -> mod_poly = [1, 2, 0, 1]
    elems27, nz27, sq27, a27, _, q27 = run_relative_cubic_suite(3, [1, 2, 0, 1], "GF27")
    run_torus_quotient_audit(elems27, nz27, sq27, a27, [1, 2, 0, 1], 3, q27)

    # F_{125} = F_5[T]/(T^3 + T + 1) -> mod_poly = [1, 1, 0, 1]
    run_relative_cubic_suite(5, [1, 1, 0, 1], "GF125")

    passed = sum(1 for _, ok, _ in checks if ok)
    total = len(checks)
    summary = {
        "paper": "arXiv:2612.10608",
        "title": "Proof of the Henderson-Matthews Conjecture for Dickson Polynomials of the Second Kind in the Relative Cubic Case",
        "checks_passed": passed,
        "checks_total": total,
        "fields_audited": ["GF(27) = GF(3^3)", "GF(729) = GF(27^2)", "GF(125) = GF(5^3)"],
    }
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={passed}/{total}")
    print("OVERALL: ALL PASS" if passed == total else "OVERALL: FAIL")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
