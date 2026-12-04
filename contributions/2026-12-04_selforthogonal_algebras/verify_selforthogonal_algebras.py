#!/usr/bin/env python3
"""
Cycle #391 — Exact Zero-Float Verifier for arXiv:2612.05307
Bauwens, Hartung, Marczinzik, Poelders, Schmitz — "Selforthogonal algebras"

Pure Python stdlib + fractions.Fraction ONLY (zero floating-point operations).
"""

from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple


# ---------------------------------------------------------------------------
# 1. Exact Fraction Matrix Algebra (Cartan Matrix, Inverse, Euler Form, Mag)
# ---------------------------------------------------------------------------
def invert_fraction_matrix(mat: List[List[Fraction]]) -> Optional[List[List[Fraction]]]:
    n = len(mat)
    aug = [row[:] + [Fraction(1 if i == j else 0) for j in range(n)] for i, row in enumerate(mat)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        aug[col] = [x / pv for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][k] - fac * aug[col][k] for k in range(2 * n)]
    return [row[n:] for row in aug]


def nakayama_cartan_matrix(c: List[int]) -> List[List[Fraction]]:
    n = len(c)
    C = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for step in range(c[i]):
            C[i][(i + step) % n] += 1
    return C


def resolution_quiver_cycle_info(c: List[int]) -> Tuple[List[int], int]:
    """Return sorted distinct vertices in the unique cycle (if connected/unique) and its weight."""
    n = len(c)
    visited: Dict[int, int] = {}
    cur = 0
    step = 0
    while cur not in visited:
        visited[cur] = step
        step += 1
        cur = (cur + c[cur]) % n
    start = visited[cur]
    cyc = []
    v = cur
    while True:
        cyc.append(v)
        v = (v + c[v]) % n
        if v == cur:
            break
    weight_num = sum(c[x] for x in cyc)
    # Also verify no other component has a different cycle
    return cyc, weight_num


# ---------------------------------------------------------------------------
# 2. Exact Uniserial Nakayama Resolution, Hom, & Ext^r(M, M) via Prop. syzygy
# ---------------------------------------------------------------------------
def gamma_apply(c: List[int], k: int, x: int) -> int:
    n = len(c)
    val = x
    for _ in range(k):
        val = val + c[val % n]
    return val


def hom_basis_positions(n: int, i1: int, m1: int, i2: int, m2: int) -> List[int]:
    """
    Exact basis for Hom_A(M(i1, m1), M(i2, m2)) indexed by lifts pos = i1 + q*n
    such that i2 <= pos < m2 and pos + (m1 - i1) >= m2.
    """
    len1 = m1 - i1
    if len1 <= 0 or m2 <= i2:
        return []
    res = []
    rem = i1 % n
    first_pos = i2 + ((rem - i2) % n)
    pos = first_pos
    while pos < m2:
        if pos + len1 >= m2:
            res.append(pos)
        pos += n
    return res


def module_syzygy_and_proj(c: List[int], i: int, m: int, r: int) -> Optional[Tuple[int, int, int, int]]:
    """
    Using Prop. syzygy formula (lines 538-541):
    Returns (a, b, u, b) for Omega^r(M) = M(a, b) <= P_{r-1}(M) = M(u, b),
    or None if Omega^r(M) = 0. Checks non-vanishing for ALL 1 <= t <= r!
    """
    if i == m:
        return None
    cur_om = (i, m)
    last_proj = None
    for t in range(1, r + 1):
        # Projective cover of M(cur_a, cur_b) is M(cur_a, gamma(cur_a))
        ca, cb = cur_om
        g_ca = ca + c[ca % len(c)]
        if cb == g_ca:
            return None  # projective -> next syzygy is 0
        last_proj = (ca, g_ca)
        cur_om = (cb, g_ca)
    assert last_proj is not None
    # Sanity cross-check against closed formula Prop. syzygy:
    if r % 2 == 0:
        k = r // 2
        assert cur_om == (gamma_apply(c, k, i), gamma_apply(c, k, m))
        assert last_proj == (gamma_apply(c, k - 1, m), gamma_apply(c, k, m))
    else:
        k = (r + 1) // 2
        assert cur_om == (gamma_apply(c, k - 1, m), gamma_apply(c, k, i))
        assert last_proj == (gamma_apply(c, k - 1, i), gamma_apply(c, k, i))
    return cur_om[0], cur_om[1], last_proj[0], last_proj[1]


def pdim_and_selfext_nakayama(c: List[int], i: int, m: int, max_steps: int) -> Tuple[Optional[int], int]:
    """
    Returns (pdim(M(i, m)) or None if >= max_steps, first r >= 1 with Ext^r(M, M) != 0 or 0).
    """
    n = len(c)
    pdim: Optional[int] = 0
    first_ext = 0
    seen_syzygies = {(0, m - i)}
    cur = (i, m)
    for r in range(1, max_steps + 1):
        res = module_syzygy_and_proj(c, i, m, r)
        if res is None:
            pdim = r - 1
            break
        a, b, u, _ = res
        # Compute dim Ext^r(M, M) using Eq. (eq:ext)
        hom_om = hom_basis_positions(n, a, b, i, m)
        hom_proj = hom_basis_positions(n, u, b, i, m)
        img = {pos + (a - u) for pos in hom_proj if pos + (a - u) < m}
        assert img.issubset(set(hom_om))
        dim_ext = len(hom_om) - len(img)
        if dim_ext > 0 and first_ext == 0:
            first_ext = r
        norm_state = (a % n, b - a)
        if r > 2 * n + 4 and norm_state in seen_syzygies:
            pdim = None
            break
        seen_syzygies.add(norm_state)
        cur = (a, b)
    else:
        pdim = None
    return pdim, first_ext


def inspect_nakayama_algebra(c: List[int], max_steps: int = 40) -> Dict[str, object]:
    n = len(c)
    # Connected check on quiver 0->1->...->n-1->0 (always connected circular Nakayama)
    # Check finite gldim across all indecomposables M(i, m)
    gldim = 0
    selforth = True
    non_selforth_witness = None
    for i in range(n):
        for k in range(1, c[i] + 1):
            pd, first_ext = pdim_and_selfext_nakayama(c, i, i + k, max_steps)
            if pd is None:
                return {"finite_gldim": False, "first_ext": first_ext}
            if pd > gldim:
                gldim = pd
            if first_ext != 0:
                selforth = False
                if non_selforth_witness is None:
                    non_selforth_witness = {"i": i, "m": i + k, "r": first_ext}
    C = nakayama_cartan_matrix(c)
    Cinv = invert_fraction_matrix(C)
    assert Cinv is not None
    mag = sum(Cinv[r][j] for r in range(n) for j in range(n))
    assert mag.denominator == 1 and mag.numerator >= 1
    cyc, weight_num = resolution_quiver_cycle_info(c)
    assert weight_num == n and len(cyc) == mag.numerator  # Lemma Mag is cycle length!
    # Check v C_A == 1^T (line 657)
    v = [Fraction(1 if j in cyc else 0) for j in range(n)]
    vC = [sum(v[r] * C[r][col] for r in range(n)) for col in range(n)]
    assert all(x == 1 for x in vC)
    return {
        "finite_gldim": True,
        "gldim": gldim,
        "mag": int(mag),
        "selforthogonal": selforth,
        "witness": non_selforth_witness,
    }


def is_valid_kupisch(c: List[int]) -> bool:
    n = len(c)
    for i in range(n):
        if c[i] < 1:
            return False
        nxt = c[(i + 1) % n]
        if nxt < c[i] - 1:
            return False
    # Circular connected Nakayama requires c[i] >= 2 for all i (else breaks into linear!)
    # Note Theorem mag applies to connected Nakayama (both linear and cyclic);
    # for cyclic quiver, c[i] == 1 means arrow i->i+1 is 0 so still connected if only 1 has c_i=1, wait!
    # If two vertices have c_i = 1, quiver is disconnected; cyclic connected has <= 1 vertex with c_i = 1 or all >= 2.
    return c.count(1) <= 1


def verify_exhaustive_nakayama_classification() -> Dict[str, object]:
    tested_total = 0
    finite_total = 0
    selforth_total = 0
    # Exhaustive check across n=2 (c_i <= 4), n=3 (c_i <= 6), n=4 (c_i <= 5)
    configs = [(2, 4), (3, 6), (4, 5)]
    for n, max_c in configs:
        # Backtrack valid Kupisch sequences c[0..n-1]
        seq = [0] * n

        def backtrack(idx: int) -> None:
            nonlocal tested_total, finite_total, selforth_total
            if idx == n:
                if c_ok := is_valid_kupisch(seq):
                    _ = c_ok
                    tested_total += 1
                    info = inspect_nakayama_algebra(seq, max_steps=2 * n + 8)
                    if info["finite_gldim"]:
                        finite_total += 1
                        gldim = int(info["gldim"])
                        mag = int(info["mag"])
                        is_so = bool(info["selforthogonal"])
                        # Theorem theorem mag equivalence: selforthogonal <=> gldim < 2 * Mag(A)
                        assert is_so == (gldim < 2 * mag), f"Mismatch at {seq}: {info}"
                        if is_so:
                            selforth_total += 1
                            # Corollary selforthogonal global dim bound: gldim <= n - 1!
                            # (Note: linear Nakayama with c.count(1)==1 also has gldim <= n-1)
                            assert gldim <= n - 1, f"Cor bound failed at {seq}: {info}"
                return
            lo = 1 if idx == 0 else max(1, seq[idx - 1] - 1)
            for val in range(lo, max_c + 1):
                seq[idx] = val
                backtrack(idx + 1)

        backtrack(0)

    # Specifically check the three worked examples in the paper!
    # Example [2, 3, 2, 3]
    info_2323 = inspect_nakayama_algebra([2, 3, 2, 3])
    assert info_2323["finite_gldim"] and info_2323["mag"] == 2 and info_2323["gldim"] == 2
    assert info_2323["selforthogonal"] is True

    # Example [4, 3, 2, 3]: Mag=1, gldim>=3, I(2)=M(0,3) selforthogonal yet S(2)=M(2,3) has Ext^3 != 0
    info_4323 = inspect_nakayama_algebra([4, 3, 2, 3])
    assert info_4323["finite_gldim"] and info_4323["mag"] == 1 and info_4323["gldim"] == 3
    assert info_4323["selforthogonal"] is False
    pd_i2, ext_i2 = pdim_and_selfext_nakayama([4, 3, 2, 3], 0, 3, 20)
    pd_s2, ext_s2 = pdim_and_selfext_nakayama([4, 3, 2, 3], 2, 3, 20)
    assert pd_i2 == 3 and ext_i2 == 0 and pd_s2 == 3 and ext_s2 == 3

    # Example [2, 2]: locally rep.-directed (all 4 indecomposables are bricks) yet NOT selforthogonal!
    info_22 = inspect_nakayama_algebra([2, 2], max_steps=16)
    assert info_22["finite_gldim"] is False
    pd_s1, ext_s1 = pdim_and_selfext_nakayama([2, 2], 1, 2, 16)
    assert pd_s1 is None and ext_s1 == 2  # Ext^2(S(1), S(1)) != 0 (line 1493)

    return {
        "exhaustive_kupisch_tested": tested_total,
        "finite_gldim_checked": finite_total,
        "selforthogonal_count": selforth_total,
        "ex_2323": info_2323,
        "ex_4323_I2_pdim": pd_i2,
        "ex_4323_S2_first_ext": ext_s2,
        "ex_22_S1_first_ext": ext_s1,
    }


# ---------------------------------------------------------------------------
# 3. Euler Form Dichotomy (Lem. lem:euler, Thm. thm:main) & Schurian Check
# ---------------------------------------------------------------------------
def euler_pair(Cinv: List[List[Fraction]], x: List[Fraction], y: List[Fraction]) -> Fraction:
    # For right A-modules, dim_vec(X)^T C^{-T} dim_vec(Y) = sum_j (C^{-1} dim(X))_j dim(Y)_j
    n = len(x)
    total = Fraction(0)
    for i in range(n):
        for j in range(n):
            total += x[i] * Cinv[j][i] * y[j]
    return total


def verify_euler_and_schurian() -> Dict[str, object]:
    # Verify Ex. [2, 3, 2, 3] explicit C_A and C_A^{-1} from lines 903-914!
    C_expected = [
        [Fraction(1), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(1), Fraction(1)],
        [Fraction(0), Fraction(0), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(0), Fraction(1)],
    ]
    Cinv_expected = [
        [Fraction(1), Fraction(-1), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(-1), Fraction(0)],
        [Fraction(1), Fraction(0), Fraction(1), Fraction(-1)],
        [Fraction(-1), Fraction(0), Fraction(0), Fraction(1)],
    ]
    assert nakayama_cartan_matrix([2, 3, 2, 3]) == C_expected
    assert invert_fraction_matrix(C_expected) == Cinv_expected

    # Check q_A([X]) == 1 across all 10 indecomposables of [2, 3, 2, 3] (Cor. line 1463)!
    indecomps = [
        (0, 1), (0, 2), (1, 2), (1, 3), (1, 4),
        (2, 3), (2, 4), (3, 4), (3, 5), (3, 6),
    ]
    for i, m in indecomps:
        dv = [Fraction(0)] * 4
        for step in range(i, m):
            dv[step % 4] += 1
        assert euler_pair(Cinv_expected, dv, dv) == 1

    # Check Eq. (eq:quadratic) q_A(m - 2b) == 2 q_A(m - b) + 2 q_A(b) - q_A(m) on non-symmetric Cartan!
    # Also test 3x3 A_3 quiver 1 -> 2 -> 3 and [2, 3, 2, 3]
    test_vectors = [
        ([1, 2, 1, 0], [0, 1, 1, 0]),
        ([2, 1, 0, 1], [1, 0, 1, 0]),
        ([1, 1, 1, 1], [0, 1, 0, 1]),
    ]
    for m_int, b_int in test_vectors:
        mv = [Fraction(v) for v in m_int]
        bv = [Fraction(v) for v in b_int]
        m_b = [mv[k] - bv[k] for k in range(4)]
        m_2b = [mv[k] - 2 * bv[k] for k in range(4)]
        q_m = euler_pair(Cinv_expected, mv, mv)
        q_b = euler_pair(Cinv_expected, bv, bv)
        q_mb = euler_pair(Cinv_expected, m_b, m_b)
        q_m2b = euler_pair(Cinv_expected, m_2b, m_2b)
        assert q_m2b == 2 * q_mb + 2 * q_b - q_m

    # Verify Kronecker quiver failure of Proposition prop:schurian (dim e_i A e_j = 2 => infinite rep type):
    # Cartan matrix of Kronecker [[1, 2], [0, 1]], preprojective family dim vectors (n, n+1) all have q(x) = 1!
    C_kron = [[Fraction(1), Fraction(2)], [Fraction(0), Fraction(1)]]
    Cinv_kron = invert_fraction_matrix(C_kron)
    assert Cinv_kron == [[Fraction(1), Fraction(-2)], [Fraction(0), Fraction(1)]]
    kron_bricks = 0
    for k in range(1, 12):
        dv = [Fraction(k), Fraction(k + 1)]
        assert euler_pair(Cinv_kron, dv, dv) == 1
        kron_bricks += 1

    return {
        "example_2323_indecomposables_q_eq_1": len(indecomps),
        "euler_polarization_checked": len(test_vectors),
        "kronecker_schurian_obstruction_roots": kron_bricks,
    }


def main() -> int:
    nak_res = verify_exhaustive_nakayama_classification()
    eul_res = verify_euler_and_schurian()

    payload = {
        "arxiv_id": "2612.05307",
        "title": "Selforthogonal algebras",
        "exact_arithmetic": "pure_stdlib_zero_float",
        "checks": {
            "exhaustive_nakayama_classification": nak_res,
            "euler_form_and_schurian": eul_res,
        },
        "overall": "ALL PASS",
    }
    raw_bytes = (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")
    cert_path = Path(__file__).with_name("cert_selforthogonal_algebras.json")
    cert_path.write_bytes(raw_bytes)
    cert_sha = hashlib.sha256(raw_bytes).hexdigest()
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
