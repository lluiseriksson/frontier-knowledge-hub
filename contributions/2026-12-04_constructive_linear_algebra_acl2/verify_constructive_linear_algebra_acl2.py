#!/usr/bin/env python3
"""
Cycle #395 — Exact Zero-Float Verifier for arXiv:2612.05738
David M. Russinoff — "A Formalization of Elementary Linear Algebra: Part III" (ACL2 2026)

Pure Python stdlib + fractions.Fraction ONLY (zero floating-point operations).
"""

from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from pathlib import Path
from typing import Callable, Dict, List, Tuple


# ---------------------------------------------------------------------------
# 1. Exact Generic Field Operations & Constructive RREF (Q and F_p)
# ---------------------------------------------------------------------------
class FieldOps:
    def __init__(self, mod_p: int = 0) -> None:
        self.p = mod_p

    def norm(self, x: Fraction) -> Fraction:
        if self.p == 0:
            return Fraction(x)
        assert x.denominator % self.p != 0
        return Fraction((x.numerator * pow(x.denominator, -1, self.p)) % self.p, 1)

    def add(self, a: Fraction, b: Fraction) -> Fraction:
        return self.norm(a + b)

    def sub(self, a: Fraction, b: Fraction) -> Fraction:
        return self.norm(a - b)

    def mul(self, a: Fraction, b: Fraction) -> Fraction:
        return self.norm(a * b)

    def inv(self, a: Fraction) -> Fraction:
        na = self.norm(a)
        assert na != 0
        if self.p == 0:
            return Fraction(1) / na
        return Fraction(pow(na.numerator, -1, self.p), 1)

    def zero(self) -> Fraction:
        return Fraction(0)

    def one(self) -> Fraction:
        return Fraction(1)


def mat_mul(A: List[List[Fraction]], B: List[List[Fraction]], F: FieldOps) -> List[List[Fraction]]:
    m, k, n = len(A), len(A[0]), len(B[0])
    assert len(B) == k
    out = []
    for i in range(m):
        row = []
        for j in range(n):
            s = F.zero()
            for r in range(k):
                s = F.add(s, F.mul(A[i][r], B[r][j]))
            row.append(s)
        out.append(row)
    return out


def transpose(A: List[List[Fraction]]) -> List[List[Fraction]]:
    if not A:
        return []
    return [[A[r][c] for r in range(len(A))] for c in range(len(A[0]))]


def row_reduce_full(
    A: List[List[Fraction]], F: FieldOps
) -> Tuple[List[List[Fraction]], List[List[Fraction]], List[int], List[int]]:
    """
    Constructive RREF matching Part II/III (Sec. 3):
    Returns (AR, P, lead_inds, free_inds) with P invertible and P * A == AR.
    """
    m = len(A)
    n = len(A[0]) if m > 0 else 0
    AR = [[F.norm(x) for x in row] for row in A]
    P = [[F.one() if i == j else F.zero() for j in range(m)] for i in range(m)]
    lead_inds: List[int] = []
    r = 0
    for c in range(n):
        if r >= m:
            break
        piv = None
        for i in range(r, m):
            if AR[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        if piv != r:
            AR[r], AR[piv] = AR[piv], AR[r]
            P[r], P[piv] = P[piv], P[r]
        inv_pv = F.inv(AR[r][c])
        AR[r] = [F.mul(x, inv_pv) for x in AR[r]]
        P[r] = [F.mul(x, inv_pv) for x in P[r]]
        for i in range(m):
            if i != r and AR[i][c] != 0:
                fac = AR[i][c]
                AR[i] = [F.sub(AR[i][k], F.mul(fac, AR[r][k])) for k in range(n)]
                P[i] = [F.sub(P[i][k], F.mul(fac, P[r][k])) for k in range(m)]
        lead_inds.append(c)
        r += 1
    lead_set = set(lead_inds)
    free_inds = [c for c in range(n) if c not in lead_set]
    assert mat_mul(P, A, F) == AR
    return AR, P, lead_inds, free_inds


# ---------------------------------------------------------------------------
# 2. Constructive vindepp / vdep-coeffs / extend-to-basis (Sec. 3)
# ---------------------------------------------------------------------------
def vcomb(c: List[Fraction], l: List[List[Fraction]], F: FieldOps) -> List[Fraction]:
    if not l:
        return []
    dim = len(l[0])
    out = [F.zero() for _ in range(dim)]
    for coeff, vec in zip(c, l):
        for j in range(dim):
            out[j] = F.add(out[j], F.mul(coeff, vec[j]))
    return out


def vindepp(l: List[List[Fraction]], F: FieldOps) -> bool:
    if not l:
        return True
    _, _, lead, _ = row_reduce_full(l, F)
    return len(lead) == len(l)


def vdep_coeffs(l: List[List[Fraction]], F: FieldOps) -> List[Fraction]:
    # Paper Sec. 3: when dependent, final row of P satisfies c * A == ar[-1] == 0!
    AR, P, lead, _ = row_reduce_full(l, F)
    assert len(lead) < len(l)
    c = P[-1]
    assert any(x != 0 for x in c)
    assert all(x == 0 for x in vcomb(c, l, F))
    return c


def extend_to_basis(l: List[List[Fraction]], vdim: int, F: FieldOps) -> List[List[Fraction]]:
    cur = [row[:] for row in l]
    basis0 = [[F.one() if i == j else F.zero() for j in range(vdim)] for i in range(vdim)]
    while len(cur) < vdim:
        assert vindepp(cur, F)
        _, _, _, free = row_reduce_full(cur, F)
        unsp = basis0[free[0]]
        cur = [unsp] + cur
    assert len(cur) == vdim and vindepp(cur, F)
    return cur


# ---------------------------------------------------------------------------
# 3. Kernel Basis, Image Basis, Bijective Inverse, & Rank-Nullity (Sec. 4 & 6)
# ---------------------------------------------------------------------------
def verify_linear_map_constructions() -> Dict[str, object]:
    cases_checked = 0
    for F in (FieldOps(0), FieldOps(5), FieldOps(7)):
        # Test matrices covering singular, rank-deficient, and invertible cases
        test_mats = [
            [[Fraction(1), Fraction(2), Fraction(3)], [Fraction(2), Fraction(4), Fraction(6)], [Fraction(0), Fraction(1), Fraction(1)]],
            [[Fraction(1), Fraction(0), Fraction(2), Fraction(1)], [Fraction(0), Fraction(1), Fraction(1), Fraction(2)], [Fraction(1), Fraction(1), Fraction(3), Fraction(3)]],
            [[Fraction(2), Fraction(1), Fraction(0)], [Fraction(1), Fraction(1), Fraction(1)], [Fraction(0), Fraction(1), Fraction(2)]],
            [[Fraction(1), Fraction(2)], [Fraction(3), Fraction(4)]],
        ]
        for M_lin in test_mats:
            # Recall row vector convention in paper: wcoords0(lin(x)) = x * M_lin,
            # so x in kernel iff x * M_lin = 0 iff M_lin^T * x^T = 0 (Eq. 727)!
            vdim = len(M_lin)
            wdim = len(M_lin[0])
            A = transpose(M_lin)
            AR, P_inv_check, lead, free = row_reduce_full(A, F)
            _ = P_inv_check
            kdim = len(free)
            idim = vdim - kdim
            assert len(lead) + len(free) == vdim

            # Construct kbasis verbatim from Eq. (761)-(797)
            kbasis: List[List[Fraction]] = []
            lead_idx_map = {col: row_k for row_k, col in enumerate(lead)}
            for j in free:
                vec = []
                for i in range(vdim):
                    if i in lead_idx_map:
                        vec.append(F.sub(F.zero(), AR[lead_idx_map[i]][j]))
                    elif i == j:
                        vec.append(F.one())
                    else:
                        vec.append(F.zero())
                # Verify vec is in kernel!
                assert all(v == 0 for v in mat_mul([vec], M_lin, F)[0])
                kbasis.append(vec)
            assert vindepp(kbasis, F)

            # Check kcoords reconstructs arbitrary kernel combinations!
            if kdim > 0:
                test_c = [F.norm(Fraction(k + 1)) for k in range(kdim)]
                x_ker = vcomb(test_c, kbasis, F)
                assert all(v == 0 for v in mat_mul([x_ker], M_lin, F)[0])
                # Sec 6 (kcoords): project x_ker onto free indices!
                kc = [x_ker[j] for j in free]
                assert vcomb(kc, kbasis, F) == x_ker

            # Extend kbasis -> extend_kbasis, take first idim images -> ibasis!
            ext_b = extend_to_basis(kbasis, vdim, F) if kdim > 0 else [
                [F.one() if i == j else F.zero() for j in range(vdim)] for i in range(vdim)
            ]
            # Verify kbasis sits at suffix [idim : vdim]
            assert ext_b[idim:] == kbasis
            ibasis = [mat_mul([v], M_lin, F)[0] for v in ext_b[:idim]]
            assert len(ibasis) == idim and vindepp(ibasis, F)

            # Check bijective inverse (Eq. 536) whenever vdim == wdim == idim!
            if vdim == wdim and idim == vdim:
                AR_inv, P_mat, _, free_m = row_reduce_full(M_lin, F)
                assert len(free_m) == 0 and AR_inv == [
                    [F.one() if i == j else F.zero() for j in range(vdim)] for i in range(vdim)
                ]
                y_test = [F.norm(Fraction(i + 2)) for i in range(wdim)]
                x_pre = mat_mul([y_test], P_mat, F)[0]
                assert mat_mul([x_pre], M_lin, F)[0] == y_test

            cases_checked += 1

    return {"linear_map_field_matrix_cases_verified": cases_checked}


# ---------------------------------------------------------------------------
# 4. Sec. 7 Application: Constructive Algebraic Minimal Polynomial via RREF
# ---------------------------------------------------------------------------
def verify_sec7_algebraic_field_extensions() -> Dict[str, object]:
    # Over E = Q(sqrt(2), sqrt(3)) with canonical basis (1, s2, s3, s2*s3) (dim 4 over Q):
    # Represent element x = c0 + c1*s2 + c2*s3 + c3*s6 as Fraction 4-tuple.
    def e_mul(a: List[Fraction], b: List[Fraction]) -> List[Fraction]:
        a0, a1, a2, a3 = a
        b0, b1, b2, b3 = b
        return [
            a0 * b0 + 2 * a1 * b1 + 3 * a2 * b2 + 6 * a3 * b3,
            a0 * b1 + a1 * b0 + 3 * a2 * b3 + 3 * a3 * b2,
            a0 * b2 + a2 * b0 + 2 * a1 * b3 + 2 * a3 * b1,
            a0 * b3 + a3 * b0 + a1 * b2 + a2 * b1,
        ]

    F = FieldOps(0)
    # 1. alpha = sqrt(2) + sqrt(3): powers 1, alpha, alpha^2, alpha^3, alpha^4 (5 vecs in Q^4 => dependent!)
    one = [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    alpha = [Fraction(0), Fraction(1), Fraction(1), Fraction(0)]
    powers = [one]
    for _ in range(4):
        powers.append(e_mul(powers[-1], alpha))
    assert not vindepp(powers, F)
    coeffs = vdep_coeffs(powers, F)
    # Normalize monic polynomial dividing by leading coeff (c_4)
    assert coeffs[4] != 0
    monic_alpha = [c / coeffs[4] for c in coeffs]
    # Expected minimal polynomial of sqrt(2) + sqrt(3): t^4 - 10 t^2 + 1!
    assert monic_alpha == [Fraction(1), Fraction(0), Fraction(-10), Fraction(0), Fraction(1)]

    # 2. Sub-element gamma = sqrt(2) in [1, gamma, gamma^2]: t^2 - 2!
    gamma = [Fraction(0), Fraction(1), Fraction(0), Fraction(0)]
    g_pows = [one, gamma, e_mul(gamma, gamma)]
    assert not vindepp(g_pows, F)
    gc = vdep_coeffs(g_pows, F)
    monic_gamma = [c / gc[2] for c in gc]
    assert monic_gamma == [Fraction(-2), Fraction(0), Fraction(1)]

    return {
        "minpoly_sqrt2_plus_sqrt3": [str(x) for x in monic_alpha],
        "minpoly_sqrt2": [str(x) for x in monic_gamma],
    }


def main() -> int:
    map_res = verify_linear_map_constructions()
    fld_res = verify_sec7_algebraic_field_extensions()

    payload = {
        "arxiv_id": "2612.05738",
        "title": "A Formalization of Elementary Linear Algebra: Part III",
        "exact_arithmetic": "pure_stdlib_zero_float",
        "checks": {
            "linear_maps_kernels_images_inverses": map_res,
            "finite_field_extension_minpolys": fld_res,
        },
        "overall": "ALL PASS",
    }
    raw_bytes = (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")
    cert_path = Path(__file__).with_name("cert_constructive_linear_algebra_acl2.json")
    cert_path.write_bytes(raw_bytes)
    cert_sha = hashlib.sha256(raw_bytes).hexdigest()
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
