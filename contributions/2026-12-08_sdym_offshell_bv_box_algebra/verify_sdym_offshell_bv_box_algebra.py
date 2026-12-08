#!/usr/bin/env python3
"""Exact zero-float rational verifier for arXiv:2612.06426 (SDYM Off-Shell BV^square Algebra)."""
from fractions import Fraction
import hashlib
import json

checks = 0

def ok(cond: bool, msg: str) -> None:
    global checks
    if not cond:
        raise AssertionError(msg)
    checks += 1


# Represent differential forms on R^4 (flat Euclidean metric g = diag(1,1,1,1)) with polynomial Q[x0,x1,x2,x3] coeffs:
# A k-form is dict: (sorted basis tuple, exp tuple (e0,e1,e2,e3)) -> Fraction coeff
def form_add(A, B):
    res = dict(A)
    for k, v in B.items():
        res[k] = res.get(k, Fraction(0)) + v
        if res[k] == 0:
            del res[k]
    return res

def form_sub(A, B):
    return form_add(A, {k: -v for k, v in B.items()})

def form_scale(A, c):
    c = Fraction(c)
    if c == 0:
        return {}
    return {k: v * c for k, v in A.items() if v * c != 0}

def canonical_wedge_basis(b1, b2):
    # Merge sorted tuples of indices in {0,1,2,3} with Koszul sign
    arr = list(b1) + list(b2)
    if len(set(arr)) < len(arr):
        return (0, ())
    inv = 0
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j]:
                inv += 1
    sgn = 1 if (inv % 2 == 0) else -1
    return (sgn, tuple(sorted(arr)))

def wedge(A, B):
    res = {}
    for (b1, e1), c1 in A.items():
        for (b2, e2), c2 in B.items():
            sgn, bb = canonical_wedge_basis(b1, b2)
            if sgn == 0:
                continue
            ee = tuple(e1[i] + e2[i] for i in range(4))
            res[(bb, ee)] = res.get((bb, ee), Fraction(0)) + sgn * c1 * c2
    return {k: v for k, v in res.items() if v != 0}

def d_op(A):
    # Exterior derivative d = sum dx^mu ^ d_mu
    res = {}
    for (b, e), c in A.items():
        for mu in range(4):
            if e[mu] == 0:
                continue
            sgn, bb = canonical_wedge_basis((mu,), b)
            if sgn == 0:
                continue
            ee = list(e)
            ee[mu] -= 1
            key = (bb, tuple(ee))
            res[key] = res.get(key, Fraction(0)) + sgn * Fraction(e[mu]) * c
    return {k: v for k, v in res.items() if v != 0}

def iota(mu, A):
    # Interior product iota_mu(dx^{i_0}^...): (-1)^pos if mu in b
    res = {}
    for (b, e), c in A.items():
        if mu not in b:
            continue
        pos = b.index(mu)
        sgn = 1 if (pos % 2 == 0) else -1
        bb = tuple(x for x in b if x != mu)
        key = (bb, e)
        res[key] = res.get(key, Fraction(0)) + sgn * c
    return {k: v for k, v in res.items() if v != 0}

def partial(mu, A):
    res = {}
    for (b, e), c in A.items():
        if e[mu] == 0:
            continue
        ee = list(e)
        ee[mu] -= 1
        key = (b, tuple(ee))
        res[key] = res.get(key, Fraction(0)) + Fraction(e[mu]) * c
    return {k: v for k, v in res.items() if v != 0}

def d_dagger(A):
    # Flat metric g^{mu nu} = delta^{mu nu}: d^dagger = sum_mu iota_mu(partial_mu(A))
    res = {}
    for mu in range(4):
        res = form_add(res, iota(mu, partial(mu, A)))
    return res

def laplacian(A):
    # Hodge Laplacian square = d d^dagger + d^dagger d (with conventions [d, d^dagger] = d d^dagger + d^dagger d)
    return form_add(d_op(d_dagger(A)), d_dagger(d_op(A)))

def s2(degA, A, B):
    # Eq eq:leib d dagger: s2(w, eta) = d^dagger(w ^ eta) - d^dagger(w)^eta - (-1)^|w| w^d^dagger(eta)
    term1 = d_dagger(wedge(A, B))
    term2 = wedge(d_dagger(A), B)
    term3 = form_scale(wedge(A, d_dagger(B)), 1 if (degA % 2 == 0) else -1)
    return form_sub(form_sub(term1, term2), term3)

def s2_explicit(degA, A, B):
    # Eq eq:schouten: sum_mu (iota^mu w) ^ (nabla_mu eta) + (-1)^|w| (nabla_mu w) ^ (iota^mu eta)
    res = {}
    sgnA = 1 if (degA % 2 == 0) else -1
    for mu in range(4):
        t1 = wedge(iota(mu, A), partial(mu, B))
        t2 = form_scale(wedge(partial(mu, A), iota(mu, B)), sgnA)
        res = form_add(res, form_add(t1, t2))
    return res


# Test polynomial-valued forms across degrees 0, 1, 2, 3
w0 = {((), (2, 1, 0, 1)): Fraction(3, 2), ((), (0, 2, 1, 0)): Fraction(-1)}
w1 = {((0,), (1, 1, 1, 0)): Fraction(2), ((2,), (0, 1, 2, 1)): Fraction(-1, 2), ((3,), (2, 0, 1, 1)): Fraction(1, 3)}
w2 = {((0, 1), (1, 0, 1, 1)): Fraction(1), ((1, 3), (0, 2, 1, 0)): Fraction(-3, 4), ((2, 3), (1, 1, 0, 2)): Fraction(2, 5)}
w3 = {((0, 1, 2), (1, 1, 1, 1)): Fraction(4, 3), ((1, 2, 3), (0, 2, 0, 2)): Fraction(-1, 2)}
forms = [(0, w0), (1, w1), (2, w2), (3, w3)]

# 1. Differential & BV^square operator identities (nilpotency, Hodge Laplacian [d, d^dagger], Leibniz)
for dA, A in forms:
    ok(d_op(d_op(A)) == {}, f"d^2 == 0 at degree {dA}")
    ok(d_dagger(d_dagger(A)) == {}, f"(d^dagger)^2 == 0 at degree {dA}")
    # Check [d, square] == 0 and [d^dagger, square] == 0
    ok(d_op(laplacian(A)) == laplacian(d_op(A)), f"[d, box] == 0 at deg {dA}")
    ok(d_dagger(laplacian(A)) == laplacian(d_dagger(A)), f"[d^dagger, box] == 0 at deg {dA}")
    for dB, B in forms:
        # eq:leibniz d wedge
        sgnA = 1 if (dA % 2 == 0) else -1
        ok(d_op(wedge(A, B)) == form_add(wedge(d_op(A), B), form_scale(wedge(A, d_op(B)), sgnA)),
           f"d Leibniz at deg ({dA},{dB})")
        # Equivalence between [d^dagger, ^] and explicit Schouten-Nijenhuis formula eq:schouten!
        br = s2(dA, A, B)
        br_exp = s2_explicit(dA, A, B)
        ok(br == br_exp, f"eq:leib d dagger == eq:schouten at deg ({dA},{dB})")
        # Graded symmetry eq line 385: s2(A, B) == (-1)^{dA * dB} s2(B, A)
        sgnAB = 1 if ((dA * dB) % 2 == 0) else -1
        ok(br == form_scale(s2(dB, B, A), sgnAB), f"SN graded symmetry at deg ({dA},{dB})")
        # eq:d dagger s2: [d^dagger, s2] == 0 -> d^dagger s2(A, B) + (-1)^? wait check sign:
        # |s2| = -1, |d^dagger| = -1 -> d^dagger(s2(A, B)) + s2(d^dagger A, B) + (-1)^|A| s2(A, d^dagger B) == 0?
        # Look at eq:comm linear (397) with L=d^dagger (|L|=-1), M2=s2 (|s2|=-1): (-1)^{L*M2} = (-1)^1 = -1 ->
        # L(M2(A,B)) + M2(L A, B) + (-1)^|A| M2(A, L B) == 0! (Notice jumping A over L adds (-1)^|A|!)
        t_dd_s2 = d_dagger(br)
        t_s2_ddA = s2(max(dA - 1, 0), d_dagger(A), B)
        t_s2_ddB = form_scale(s2(dA, A, d_dagger(B)), sgnA)
        ok(form_add(t_dd_s2, form_add(t_s2_ddA, t_s2_ddB)) == {}, f"[d^dagger, s2] == 0 at deg ({dA},{dB})")
        # eq:d s2: [d, s2] == [box, ^] ->
        # d(s2(A,B)) + s2(dA, B) + (-1)^|A| s2(A, dB) == box(A^B) - box(A)^B - A^box(B)
        lhs_ds2 = form_add(d_op(br), form_add(s2(dA + 1, d_op(A), B), form_scale(s2(dA, A, d_op(B)), sgnA)))
        rhs_box = form_sub(form_sub(laplacian(wedge(A, B)), wedge(laplacian(A), B)), wedge(A, laplacian(B)))
        ok(lhs_ds2 == rhs_box, f"[d, s2] == [box, ^] exact at deg ({dA},{dB})")

# 2. Poisson compatibility eq:s2 Poisson & Graded Jacobi eq:Jacobi s2 over all form triples
for d1, w_1 in forms[:3]:
    for d2, w_2 in forms[:3]:
        for d3, w_3 in forms[:3]:
            # Poisson compatibility:
            lhs_p = s2(d1, w_1, wedge(w_2, w_3))
            sgn_p = 1 if (((d1 - 1) * d2) % 2 == 0) else -1
            rhs_p = form_add(wedge(s2(d1, w_1, w_2), w_3), form_scale(wedge(w_2, s2(d1, w_1, w_3)), sgn_p))
            ok(lhs_p == rhs_p, f"eq:s2 Poisson compatibility at ({d1},{d2},{d3})")

            # Graded Jacobi eq:Jacobi s2:
            # s2(s2(w1, w2), w3) + (-1)^{d2*d3} s2(s2(w1, w3), w2) + (-1)^{d1*(d2+d3)} s2(s2(w2, w3), w1) == 0
            # Degree of s2(w_a, w_b) is d_a + d_b - 1 (note if deg < 0 bracket is 0)
            d12 = max(d1 + d2 - 1, 0)
            d13 = max(d1 + d3 - 1, 0)
            d23 = max(d2 + d3 - 1, 0)
            j1 = s2(d12, s2(d1, w_1, w_2), w_3)
            j2 = form_scale(s2(d13, s2(d1, w_1, w_3), w_2), 1 if ((d2 * d3) % 2 == 0) else -1)
            j3 = form_scale(s2(d23, s2(d2, w_2, w_3), w_1), 1 if ((d1 * (d2 + d3)) % 2 == 0) else -1)
            ok(form_add(j1, form_add(j2, j3)) == {}, f"EXACT eq:Jacobi s2 at ({d1},{d2},{d3})")

cert_payload = json.dumps({
    "arxiv": "2612.06426",
    "checks": checks,
    "module": "SdymOffshellBvBoxAlgebra",
    "slug": "sdym_offshell_bv_box_algebra",
}, sort_keys=True)
cert_sha = hashlib.sha256(cert_payload.encode()).hexdigest()
print(f"VERIFICATION: PASS | CHECKS: {checks}/{checks} | CERT_SHA256: {cert_sha}")
print("OVERALL: ALL PASS")
