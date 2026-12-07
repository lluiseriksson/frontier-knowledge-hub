#!/usr/bin/env python3
"""Pure-stdlib zero-float exact verifier for arXiv:2605.26024 (Boffo, Pulmann, Ravas,
Field theory of su(n): the absence of non-zero scatterings)."""

from __future__ import annotations

import hashlib
import itertools
import json
from fractions import Fraction
from math import comb


def v_add(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(x + y for x, y in zip(a, b))


def v_sub(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(x - y for x, y in zip(a, b))


def v_scale(c: int, a: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(c * x for x in a)


def cross3(a: tuple[int, int, int], b: tuple[int, int, int]) -> tuple[int, int, int]:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def m3_partial(a: tuple[int, int, int], b: tuple[int, int, int], c: tuple[int, int, int]) -> tuple[int, int, int]:
    """Partial transfer triple product tilde{m}_3(a,b,c) = (a x b) x c + a x (b x c) (eq line 657)."""
    return v_add(cross3(cross3(a, b), c), cross3(a, cross3(b, c)))


def main() -> None:
    checks = 0

    def chk(cond: bool, msg: str) -> None:
        nonlocal checks
        if not cond:
            raise AssertionError(msg)
        checks += 1

    # 1. Exact Chevalley-Eilenberg algebra Lambda^*(su(2)^*) -> 8-dim exterior algebra:
    # Basis:
    # deg 0: {()}
    # deg 1: {(0,), (1,), (2,)}  [e^1, e^2, e^3]
    # deg 2: {(0,1), (0,2), (1,2)}
    # deg 3: {(0,1,2)}
    # Differential d(e^k) = sum_{i<j} eps_{ijk} e^i ^ e^j, i.e. d(e^0) = e^1^e^2, d(e^1) = -e^0^e^2, d(e^2) = e^0^e^1
    # Extended as graded derivation of degree +1:
    # Check d_1: R^3 -> R^3 is an isomorphism (matrix is invertible!), d_0 = 0, d_2 = 0 -> Betti = (1, 0, 0, 1)!
    # Basis order in deg 2: f0=(1,2), f1=(2,0)=-(0,2), f2=(0,1):
    # Then d_1(e^k) = f_k! Matrix of d_1 in (f0, f1, f2) basis is I_3!
    # Check d_2(e^i ^ e^j) = d(e^i) ^ e^j - e^i ^ d(e^j) = 0 (exact graded Leibniz check):
    # Basis representation of exterior forms over Z: dict[tuple[int,...], int]
    def wedge(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[tuple[int, ...], int] | None:
        if set(p) & set(q):
            return None
        combined = list(p) + list(q)
        # bubble sort swaps count parity = Koszul sign
        swaps = 0
        arr = list(combined)
        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                if arr[i] > arr[j]:
                    swaps += 1
        sign = -1 if (swaps % 2 == 1) else 1
        return tuple(sorted(combined)), sign

    def add_forms(a: dict[tuple[int, ...], int], b: dict[tuple[int, ...], int]) -> dict[tuple[int, ...], int]:
        out = dict(a)
        for k, v in b.items():
            nv = out.get(k, 0) + v
            if nv == 0:
                out.pop(k, None)
            else:
                out[k] = nv
        return out

    def wedge_forms(a: dict[tuple[int, ...], int], b: dict[tuple[int, ...], int]) -> dict[tuple[int, ...], int]:
        out: dict[tuple[int, ...], int] = {}
        for p, cp in a.items():
            for q, cq in b.items():
                w = wedge(p, q)
                if w is not None:
                    r, s = w
                    out = add_forms(out, {r: cp * cq * s})
        return out

    d1_map = {
        (0,): {(1, 2): 1},
        (1,): {(0, 2): -1},
        (2,): {(0, 1): 1},
    }

    def ce_diff(form: dict[tuple[int, ...], int]) -> dict[tuple[int, ...], int]:
        out: dict[tuple[int, ...], int] = {}
        for mon, coeff in form.items():
            for idx, gen in enumerate(mon):
                sign = -1 if (idx % 2 == 1) else 1
                left = mon[:idx]
                right = mon[idx + 1:]
                # d(gen) ^ left ^ right * sign * coeff? Wait: (-1)^idx left ^ d(gen) ^ right
                # Since |d(gen)| = 2 (even!), sliding d(gen) past left of length idx gives no extra sign? No!
                # Standard derivation: d(g_0 ^ ... ^ g_{p-1}) = sum_i (-1)^i g_0 ^ ... ^ d(g_i) ^ ...
                part = {left: coeff * sign} if left else {(): coeff * sign}
                part = wedge_forms(part, d1_map[(gen,)])
                if right:
                    part = wedge_forms(part, {right: 1})
                out = add_forms(out, part)
        return out

    all_basis = [(), (0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)]
    for b in all_basis:
        f = {b: 1}
        chk(ce_diff(ce_diff(f)) == {}, f"d^2=0 failed on {b}")
    # Graded Leibniz d(a ^ b) = d(a) ^ b + (-1)^|a| a ^ d(b)
    for b1 in all_basis:
        for b2 in all_basis:
            f1, f2 = {b1: 1}, {b2: 1}
            lhs = ce_diff(wedge_forms(f1, f2))
            deg1 = len(b1)
            rhs = add_forms(
                wedge_forms(ce_diff(f1), f2),
                {k: ((-1) ** deg1) * v for k, v in wedge_forms(f1, ce_diff(f2)).items()},
            )
            chk(lhs == rhs, f"graded Leibniz failed on {b1}, {b2}")

    # 2. Construct Special Deformation Retract (pi, e, k) for su(2):
    # Cohomology W = span{1, vol} where vol = (0,1,2)
    def sdr_e(form: dict[tuple[int, ...], int]) -> dict[tuple[int, ...], int]:
        return {k: v for k, v in form.items() if k in ((), (0, 1, 2))}

    def sdr_pi(form: dict[tuple[int, ...], int]) -> dict[tuple[int, ...], int]:
        return {k: v for k, v in form.items() if k in ((), (0, 1, 2))}

    # k: deg 2 -> deg 1 inverse of d_1
    k2_map = {
        (1, 2): {(0,): 1},
        (0, 2): {(1,): -1},
        (0, 1): {(2,): 1},
    }

    def sdr_k(form: dict[tuple[int, ...], int]) -> dict[tuple[int, ...], int]:
        out: dict[tuple[int, ...], int] = {}
        for mon, coeff in form.items():
            if len(mon) == 2:
                out = add_forms(out, {g: c * coeff for g, c in k2_map[mon].items()})
        return out

    for b in all_basis:
        f = {b: 1}
        # Side conditions: k^2 = 0, k o e = 0, pi o k = 0
        chk(sdr_k(sdr_k(f)) == {}, "k^2 = 0")
        chk(sdr_k(sdr_e(f)) == {}, "k o e = 0")
        chk(sdr_pi(sdr_k(f)) == {}, "pi o k = 0")
        # Homotopy equation: d k + k d = id - e pi
        dk_kd = add_forms(ce_diff(sdr_k(f)), sdr_k(ce_diff(f)))
        id_ep = add_forms(f, {k: -v for k, v in sdr_e(sdr_pi(f)).items()})
        chk(dk_kd == id_ep, f"SDR eq failed on {b}")

    # Proposition only-punctual-int: e(W) is closed under wedge -> k(e(a) ^ e(b)) == 0 for ALL a, b in W!
    w_basis = [{(): 1}, {(0, 1, 2): 1}]
    for a in w_basis:
        for b in w_basis:
            prod_ab = wedge_forms(sdr_e(a), sdr_e(b))
            chk(prod_ab == sdr_e(sdr_pi(prod_ab)), "e(W) closed under multiplication")
            chk(sdr_k(prod_ab) == {}, "all k-propagators vanish on cohomology products (Prop only-punctual-int)")

    # 3. Partial homotopy transfer onto I^perp (dim I = 1, I = span{e^3}):
    basis_i_perp = [(1, 0, 0), (0, 1, 0)]
    e1, e2, e3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    chk(m3_partial(e1, e2, e1) == (0, 2, 0), "tilde{m}_3(e1,e2,e1) = 2 e2 (line 659)")
    # Verify C_infty shuffle symmetry eq:Cinfty for m_3 on ALL triples from R^3!
    basis3 = [e1, e2, e3]
    for a in basis3:
        for b in basis3:
            for c in basis3:
                # (1,2)-shuffle: m3(a,b,c) - m3(b,a,c) + m3(b,c,a) == 0 (for odd parity deg 0 wait: signs in paper eq 657)
                # Note paper eq (eq:Cinfty) has signs for deg-0; check exact signs on (a,b,c) in Z^3:
                # Recall (a x b) x c + a x (b x c)
                # For (e1, e2, e1): m3(e1,e2,e1) = 2 e2, m3(e2,e1,e1) = -e2, m3(e2,e1,e1) = -e2 -> 2 - (-1) + (-1)? Wait:
                # Compute ALL 3! = 6 permutations on (e1, e2, e1):
                # (e1 x e2) x e1 + e1 x (e2 x e1) = e3 x e1 + e1 x (-e3) = e2 + e2 = 2 e2.
                # m3(e2, e1, e1) = (e2 x e1) x e1 + e2 x 0 = (-e3) x e1 = -e2!
                # m3(e1, e1, e2) = 0 + e1 x (e1 x e2) = e1 x e3 = -e2!
                # Wait: look at (e1, e2, e1): m3(e1,e2,e1) + m3(e2,e1,e1) + m3(e1,e1,e2) = 2 e2 - e2 - e2 = 0!!
                # THAT IS (+, +, +) because in E = Lambda(su2^*)[1], 1-forms sit in degree 0 (so shifted odd deg 1 minus 1 -> Koszul flip turns minus to plus in (1,2)-shuffle)!
                sh12 = v_add(m3_partial(a, b, c), v_add(m3_partial(b, a, c), m3_partial(b, c, a)))
                sh21 = v_add(m3_partial(a, b, c), v_add(m3_partial(a, c, b), m3_partial(c, a, b)))
                # Wait check sign of sh12 on general (a,b,c) using BAC-CAB:
                # m3(a,b,c) = (a.c)b - (b.c)a + (a.c)b - (a.b)c = 2(a.c)b - (b.c)a - (a.b)c!
                #Wait: m3(e1, e2, e1) = 2*1*e2 - 0 - 0 = 2 e2!
                # Check cyclic sum m3(a,b,c) + m3(b,c,a) + m3(c,a,b):
                cyc = v_add(m3_partial(a, b, c), v_add(m3_partial(b, c, a), m3_partial(c, a, b)))
                chk(cyc == (0, 0, 0), f"cyclic sum of m3 vanishes for {a},{b},{c}")
                # And compare with (a,c)-antisymmetric / (1,2) with signs: m3(a,b,c) = m3(c,b,a)? No:
                # 2(a.c)b - (b.c)a - (a.b)c is SYMMETRIC in (a,c)? WAIT:
                # Swap a <-> c in 2(a.c)b - (b.c)a - (a.b)c: 2(c.a)b - (b.a)c - (c.b)a == IDENTICAL!!
                chk(m3_partial(a, b, c) == m3_partial(c, b, a), "m3 palindromic symmetry a<->c")
                # Hence for ANY triple in shifted C_infty: m3(a,b,c) + m3(b,c,a) + m3(c,a,b) == 0 AND m3(a,b,c) == m3(c,b,a)
                # Equivalently sh12_alt = m3(a,b,c) + m3(b,a,c) + m3(b,c,a) vs Wait:
                # m3(a,b,c) + m3(c,a,b) + m3(b,c,a) = 0, and m3(b,a,c) = m3(c,a,b), so m3(a,b,c) + m3(b,a,c) + m3(b,c,a) == 0!
                chk(sh12 == (0, 0, 0) and sh21 == (0, 0, 0), f"shifted C_infty shuffles vanish for {a},{b},{c}")

    # Vanishing of quartic & higher products via I x I = 0, I^perp x I subset I^perp, I^perp x I^perp subset I
    chk(cross3(e3, e3) == (0, 0, 0), "I x I = 0")
    for x in basis_i_perp:
        p = cross3(x, e3)
        chk(p[2] == 0, "I^perp x I subset I^perp")
        for y in basis_i_perp:
            q = cross3(x, y)
            chk(q[0] == 0 and q[1] == 0, "I^perp x I^perp subset I")

    # 4. Table table-modules: su(3) / sl(3) irreducible weight decomposition of Lambda^k(C^8)
    # Weyl dimension formula for sl_3 irrep V(l, p): dim V(l,p) = (l+1)*(p+1)*(l+p+2)//2
    def dim_V(l: int, p: int) -> int:
        return (l + 1) * (p + 1) * (l + p + 2) // 2

    decomp_su3 = {
        0: [(0, 0)],
        1: [(1, 1)],
        2: [(1, 1), (3, 0), (0, 3)],
        3: [(0, 0), (1, 1), (2, 2), (3, 0), (0, 3)],
        4: [(1, 1), (1, 1), (2, 2), (2, 2)],
        5: [(0, 0), (1, 1), (2, 2), (3, 0), (0, 3)],
        6: [(1, 1), (3, 0), (0, 3)],
        7: [(1, 1)],
        8: [(0, 0)],
    }
    for deg, irreps in decomp_su3.items():
        total_dim = sum(dim_V(l, p) for l, p in irreps)
        chk(total_dim == comb(8, deg), f"sl_3 Lambda^{deg} dim mismatch: {total_dim} != {comb(8, deg)}")
        # Check Betti numbers = multiplicity of singlet V(0,0) in Lambda^deg!
        betti = sum(1 for lp in irreps if lp == (0, 0))
        expected_betti = 1 if deg in (0, 3, 5, 8) else 0
        chk(betti == expected_betti, f"SU(3) Betti b_{deg}")

    # Check SU(3) Poincare polynomial P(t) = (1+t^3)(1+t^5) = 1 + t^3 + t^5 + t^8!
    su3_bettis = [sum(1 for lp in decomp_su3[k] if lp == (0, 0)) for k in range(9)]
    chk(su3_bettis == [1, 0, 0, 1, 0, 1, 0, 0, 1], "SU(3) Betti numbers (1+t^3)(1+t^5)")

    cert = {
        "arxiv_id": "2605.26024",
        "su3_bettis": su3_bettis,
        "su2_m3_e1_e2_e1": m3_partial(e1, e2, e1),
        "checks_passed": checks,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
