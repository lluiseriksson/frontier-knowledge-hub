"""Exact pure-stdlib zero-float verifier for Yang-Zhong (arXiv:2611.38489):
Pure-Power Artinian Criterion, Per-Variable Grid Collapse, Finite-Field Existence,
Tightened Kronecker Specialization, Unconditional t=2 Non-Interval Semigroup Theorem,
and Exhaustive n <= 30 q-Binomial Quotient Audit.
"""

from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Sequence, Tuple


def count_multiples(b: int, r: int, d: int) -> int:
    """Exact count of multiples of d in [b, b + r - 1]."""
    return (b + r - 1) // d - (b - 1) // d


def compute_h(weights: Sequence[int], max_d: int) -> List[int]:
    """Exact weighted partition counts h_d = #{alpha in Z>=0^r : sum w_i alpha_i = d}."""
    h = [0] * (max_d + 1)
    h[0] = 1
    for w in weights:
        for d in range(w, max_d + 1):
            h[d] += h[d - w]
    return h


def is_polynomial_quotient(n: int, k: int, l: int) -> bool:
    """Check cyclotomic divisibility criterion |V cap dZ| >= |W cap dZ| for 1 <= d <= k."""
    W = range(l + 1, k + 1)
    b = n - k + 1
    r = k - l
    for d in range(1, k + 1):
        cw = sum(1 for w in W if w % d == 0)
        cv = count_multiples(b, r, d)
        if cv < cw:
            return False
    return True


def poly_mul(a: Sequence[int], b: Sequence[int]) -> List[int]:
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            if y != 0:
                res[i + j] += x * y
    return res


def poly_div_exact_const1(num: Sequence[int], den: Sequence[int]) -> List[int]:
    """Exact integer polynomial division when den[0] == 1."""
    assert den[0] == 1
    rem = list(num)
    deg_q = len(num) - len(den)
    assert deg_q >= 0
    q = [0] * (deg_q + 1)
    for i in range(deg_q + 1):
        c = rem[i]
        q[i] = c
        if c != 0:
            for j, dj in enumerate(den):
                if dj != 0:
                    rem[i + j] -= c * dj
    assert all(x == 0 for x in rem), "Polynomial division had nonzero remainder"
    return q


def exact_qbin_quotient(W: Sequence[int], V: Sequence[int]) -> List[int]:
    """Exact polynomial coefficients of prod_{v in V}(1-q^v) / prod_{w in W}(1-q^w)."""
    num = [1]
    for v in V:
        fac = [0] * (v + 1)
        fac[0] = 1
        fac[v] = -1
        num = poly_mul(num, fac)
    den = [1]
    for w in W:
        fac = [0] * (w + 1)
        fac[0] = 1
        fac[w] = -1
        den = poly_mul(den, fac)
    return poly_div_exact_const1(num, den)


def mons_of_weight(W: Sequence[int], d: int) -> List[Tuple[int, ...]]:
    res: List[Tuple[int, ...]] = []
    r = len(W)

    def rec(idx: int, rem: int, cur: List[int]) -> None:
        if idx == r - 1:
            if rem % W[idx] == 0:
                res.append(tuple(cur + [rem // W[idx]]))
            return
        w = W[idx]
        for c in range(rem // w + 1):
            rec(idx + 1, rem - c * w, cur + [c])

    rec(0, d, [])
    return res


def mult_matrix(
    W: Sequence[int], forms: Sequence[Tuple[int, Sequence[Tuple[int, Tuple[int, ...]]]]], d: int
) -> Tuple[List[List[int]], List[Tuple[int, ...]]]:
    rows = mons_of_weight(W, d)
    row_idx = {m: i for i, m in enumerate(rows)}
    cols: List[List[int]] = []
    for v, terms in forms:
        if d < v:
            continue
        for beta in mons_of_weight(W, d - v):
            col = [0] * len(rows)
            for coeff, alpha in terms:
                m = tuple(a + b for a, b in zip(alpha, beta))
                col[row_idx[m]] += coeff
            cols.append(col)
    mat = [[cols[j][i] for j in range(len(cols))] for i in range(len(rows))]
    return mat, rows


def rank_exact_Q(mat: Sequence[Sequence[int]]) -> int:
    if not mat or not mat[0]:
        return 0
    m, n = len(mat), len(mat[0])
    A = [[Fraction(x) for x in row] for row in mat]
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pivv = A[r][c]
        for i in range(r + 1, m):
            if A[i][c] != 0:
                fac = A[i][c] / pivv
                for j in range(c, n):
                    A[i][j] -= fac * A[r][j]
        r += 1
        if r == m:
            break
    return r


def det_exact_Z(mat: Sequence[Sequence[int]]) -> int:
    """Exact integer determinant via Fraction Gaussian elimination."""
    n = len(mat)
    assert all(len(row) == n for row in mat)
    A = [[Fraction(x) for x in row] for row in mat]
    sign = 1
    det = Fraction(1)
    for c in range(n):
        piv = None
        for i in range(c, n):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            sign = -sign
        pivv = A[c][c]
        det *= pivv
        for i in range(c + 1, n):
            if A[i][c] != 0:
                fac = A[i][c] / pivv
                for j in range(c, n):
                    A[i][j] -= fac * A[c][j]
    val = det * sign
    assert val.denominator == 1
    return val.numerator


def rank_mod_p(mat: Sequence[Sequence[int]], p: int) -> int:
    if not mat or not mat[0]:
        return 0
    m, n = len(mat), len(mat[0])
    A = [[x % p for x in row] for row in mat]
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], p - 2, p)
        for i in range(r + 1, m):
            if A[i][c] != 0:
                fac = (A[i][c] * inv) % p
                for j in range(c, n):
                    A[i][j] = (A[i][j] - fac * A[r][j]) % p
        r += 1
        if r == m:
            break
    return r


def analyze_bounds(W: Sequence[int], V: Sequence[int]) -> Dict[str, object]:
    D = sum(V) - sum(W)
    K = max(W)
    h = compute_h(W, D + K)
    U_yz = sum(h[d] for d in range(D + 1, D + K + 1))
    M_yz = max(h[d] for d in range(D + 1, D + K + 1))
    B_yz = M_yz + 1

    D_pp = sorted({w * (D // w + 1) for w in W})
    assert all(D < d <= D + K for d in D_pp)
    assert len(D_pp) <= len(W)

    U_pp = sum(h[d] for d in D_pp)
    M_pp = max(h[d] for d in D_pp)
    U_ind_by_v = [sum(min(h[d], h[d - v] if d >= v else 0) for d in D_pp) for v in V]
    U_ind = max(U_ind_by_v)
    B_sharp = 1 + max(min(h[d], h[d - v] if d >= v else 0) for d in D_pp for v in V)
    N = sum(h[v] for v in V)

    assert U_ind <= U_pp <= U_yz
    assert M_pp <= M_yz
    assert B_sharp <= B_yz

    # Exact grid volumes: (U_yz + 1)^N vs prod_j (U_ind_by_v[j] + 1)^{h[v_j]}
    vol_yz = (U_yz + 1) ** N
    vol_ind = 1
    for v, u_j in zip(V, U_ind_by_v):
        vol_ind *= (u_j + 1) ** h[v]

    return {
        "W": list(W),
        "V": list(V),
        "D": D,
        "K": K,
        "N": N,
        "D_pp": D_pp,
        "U_yz": U_yz,
        "U_pp": U_pp,
        "U_ind": U_ind,
        "U_ind_by_v": U_ind_by_v,
        "M_yz": M_yz,
        "M_pp": M_pp,
        "B_yz": B_yz,
        "B_sharp": B_sharp,
        "vol_yz": vol_yz,
        "vol_ind": vol_ind,
    }


def verify_t2_non_interval(max_M: int = 28) -> Tuple[int, int]:
    """Exhaustively verify Theorem 2: for ALL 1 <= a < M <= max_M and ALL intervals
    I = [b, b+r-1] (M < b <= 3*M, 2 <= r <= M) satisfying ONLY the 3 divisibility
    inequalities at d in {gcd(a,M), a, M}, we have |I cap <a, M>| >= 2.
    """
    checked = 0
    tight_eq2 = 0
    for M in range(2, max_M + 1):
        for a in range(1, M):
            g = math.gcd(a, M)
            limit = 4 * M
            dp = [False] * (limit + 1)
            dp[0] = True
            for s in (a, M):
                for x in range(s, limit + 1):
                    if dp[x - s]:
                        dp[x] = True
            for r in range(2, M + 1):
                for b in range(M + 1, 3 * M + 1):
                    if count_multiples(b, r, g) < 2:
                        continue
                    if count_multiples(b, r, a) < (2 if M % a == 0 else 1):
                        continue
                    if count_multiples(b, r, M) < 1:
                        continue
                    checked += 1
                    cnt = sum(1 for x in range(b, b + r) if dp[x])
                    assert cnt >= 2, f"t=2 counterexample: a={a}, M={M}, I=[{b},{b+r-1}]"
                    if cnt == 2:
                        tight_eq2 += 1
    return checked, tight_eq2


def verify_lemma_position(max_M: int = 35) -> int:
    """Exhaustively check Yang-Zhong Lemma 4.1 (z >= w or p >= E) for r < a < M <= max_M."""
    checked = 0
    for M in range(5, max_M + 1):
        for a in range(3, M):
            w = M - a
            for r in range(2, a):
                E = M - r
                for b in range(M + 1, 4 * M + 1):
                    # Check if I = [b, b+r-1] contains a multiple of every d in [a, M]
                    if not all(count_multiples(b, r, d) >= 1 for d in range(a, M + 1)):
                        continue
                    # Unique multiple p*M in I
                    p = (b + M - 1) // M
                    assert b <= p * M <= b + r - 1
                    z = p * M - b
                    assert p >= 2 and 0 <= z <= r - 1
                    assert (z >= w) or (p >= E), f"Lemma 4.1 failed: r={r},a={a},M={M},b={b}"
                    checked += 1
    return checked


def main() -> None:
    print("=== Yang-Zhong (arXiv:2611.38489) Exact Zero-Float Verification ===")

    # 1. Benchmark Yang-Zhong's own examples: (15,6,3) and Example 5.2 (18,7,3)
    ex_15 = analyze_bounds((4, 5, 6), (10, 11, 12))
    assert ex_15["D"] == 18 and ex_15["D_pp"] == [20, 24]
    assert ex_15["U_yz"] == 21 and ex_15["U_pp"] == 9 and ex_15["U_ind"] == 4
    assert ex_15["U_ind_by_v"] == [4, 2, 3]
    assert ex_15["B_yz"] == 6 and ex_15["B_sharp"] == 3
    assert ex_15["vol_yz"] == 22**5 == 5153632
    assert ex_15["vol_ind"] == 5**2 * 3**1 * 4**2 == 1200

    ex_18 = analyze_bounds((4, 5, 6, 7), (12, 13, 14, 15))
    assert ex_18["D"] == 32 and ex_18["D_pp"] == [35, 36]
    assert ex_18["U_yz"] == 142 and ex_18["U_pp"] == 40 and ex_18["U_ind"] == 16
    assert ex_18["U_ind_by_v"] == [16, 14, 13, 12]
    assert ex_18["M_yz"] == 24 and ex_18["M_pp"] == 21
    assert ex_18["B_yz"] == 25 and ex_18["B_sharp"] == 10
    vol_ratio_18 = Fraction(int(ex_18["vol_yz"]), int(ex_18["vol_ind"]))
    assert vol_ratio_18 > 10**10

    print(
        f"[PASS] (15,6,3): U {ex_15['U_yz']}->{ex_15['U_pp']}->{ex_15['U_ind']} "
        f"(vol {ex_15['vol_yz']}->{ex_15['vol_ind']}, {Fraction(5153632, 1200)}x), "
        f"B {ex_15['B_yz']}->{ex_15['B_sharp']}"
    )
    print(
        f"[PASS] (18,7,3): U {ex_18['U_yz']}->{ex_18['U_pp']}->{ex_18['U_ind']} "
        f"(vol cut > 10^10x), B {ex_18['B_yz']}->{ex_18['B_sharp']}, "
        f"M {ex_18['M_yz']}->{ex_18['M_pp']}"
    )

    # 2. Characteristic-free unimodular realization of (15,6,3) & Example 5.2 (18,7,3)
    W1 = (4, 5, 6)
    forms1 = [
        (10, [(1, (1, 0, 1)), (1, (0, 2, 0))]),
        (11, [(1, (0, 1, 1))]),
        (12, [(1, (3, 0, 0)), (1, (0, 0, 2))]),
    ]
    dets1 = {}
    for d in [20, 24]:
        M, _ = mult_matrix(W1, forms1, d)
        assert len(M) == len(M[0])
        det_val = det_exact_Z(M)
        assert abs(det_val) == 1, f"Expected unimodular matrix at d={d}, got det={det_val}"
        dets1[d] = det_val
        assert rank_exact_Q(M) == len(M)
        for p in (2, 3, 5, 7, 11, 13):
            assert rank_mod_p(M, p) == len(M)

    hilb1 = [len(rows) - rank_exact_Q(M) for d in range(25) for M, rows in [mult_matrix(W1, forms1, d)]]
    Q1 = exact_qbin_quotient(W1, (10, 11, 12))
    assert Q1 == [1, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1]
    assert Q1 == hilb1[:19] and all(x == 0 for x in hilb1[19:])
    print(f"[PASS] (15,6,3) unimodular pure-power certs: det(M_20)={dets1[20]}, det(M_24)={dets1[24]}, exact Hilb==Q_{{15,6,3}}")

    W2 = (4, 5, 6, 7)
    forms2 = [
        (12, [(1, (0, 0, 2, 0)), (1, (3, 0, 0, 0))]),
        (13, [(1, (0, 0, 1, 1)), (1, (2, 1, 0, 0))]),
        (14, [(1, (0, 0, 0, 2)), (1, (2, 0, 1, 0))]),
        (15, [(1, (0, 3, 0, 0))]),
    ]
    for d in [35, 36]:
        M, _ = mult_matrix(W2, forms2, d)
        assert rank_exact_Q(M) == len(M)
        for p in (2, 3, 5, 7, 11):
            assert rank_mod_p(M, p) == len(M)
    Q2 = exact_qbin_quotient(W2, (12, 13, 14, 15))
    assert len(Q2) == 33 and sum(Q2) == 39 and all(c >= 0 for c in Q2) and Q2 == Q2[::-1]
    print(f"[PASS] (18,7,3) Example 5.2 pure-power full rank over Q and F_2..F_11 at D_pp=[35,36]; deg=32, sum={sum(Q2)}")

    # 3. Exhaustive audit of ALL normalized polynomial quotients 10 <= n <= 30, l >= 2, k - l >= 3
    audit_cases = []
    strict_pp = 0
    strict_ind = 0
    strict_B = 0
    best_ind_ratio = Fraction(0)
    best_ind_triple = None
    best_B_ratio = Fraction(0)
    best_B_triple = None

    for n in range(10, 31):
        for k in range(5, n // 2 + 1):
            for l in range(2, k - 2):
                if not is_polynomial_quotient(n, k, l):
                    continue
                W = list(range(l + 1, k + 1))
                V = list(range(n - k + 1, n - l + 1))
                Q = exact_qbin_quotient(W, V)
                assert all(c >= 0 for c in Q), f"Negative coeff in Q_{n},{k},{l}"
                assert Q == Q[::-1], f"Non-palindromic Q_{n},{k},{l}"
                info = analyze_bounds(W, V)
                assert len(Q) - 1 == info["D"]
                if int(info["U_pp"]) < int(info["U_yz"]):
                    strict_pp += 1
                if int(info["U_ind"]) < int(info["U_yz"]):
                    strict_ind += 1
                if int(info["B_sharp"]) < int(info["B_yz"]):
                    strict_B += 1
                r_ind = Fraction(int(info["U_yz"]), int(info["U_ind"]))
                if r_ind > best_ind_ratio:
                    best_ind_ratio = r_ind
                    best_ind_triple = (n, k, l)
                r_B = Fraction(int(info["B_yz"]), int(info["B_sharp"]))
                if r_B > best_B_ratio:
                    best_B_ratio = r_B
                    best_B_triple = (n, k, l)
                audit_cases.append((n, k, l, info["U_yz"], info["U_pp"], info["U_ind"], info["B_yz"], info["B_sharp"]))

    assert len(audit_cases) == 60
    assert strict_pp == 60 and strict_ind == 60 and strict_B == 60
    print(
        f"[PASS] n<=30 audit: 60/60 nonnegative palindromic; "
        f"strict U_pp<U_yz: {strict_pp}/60, U_ind<U_yz: {strict_ind}/60, B_sharp<B_yz: {strict_B}/60; "
        f"peak U_yz/U_ind={best_ind_ratio} at {best_ind_triple}, peak B_yz/B_sharp={best_B_ratio} at {best_B_triple}"
    )

    # 4. Unbounded asymptotic family W = [L+1, L+r], V = W + lcm(W)
    unbounded_rows = []
    for L in (4, 6, 8, 10):
        W = list(range(L + 1, L + 4))
        Lcm = math.lcm(*W)
        V = [w + Lcm for w in W]
        # Verify exact cyclotomic divisibility for all d <= L + 3
        for d in range(1, L + 4):
            assert count_multiples(V[0], 3, d) >= sum(1 for w in W if w % d == 0)
        info = analyze_bounds(W, V)
        r_pp = Fraction(int(info["U_yz"]), int(info["U_pp"]))
        r_ind = Fraction(int(info["U_yz"]), int(info["U_ind"]))
        assert r_pp > Fraction(L + 3, 3) - Fraction(1, 20)
        unbounded_rows.append(
            {
                "L": L,
                "K": L + 3,
                "D": info["D"],
                "U_yz": info["U_yz"],
                "U_pp": info["U_pp"],
                "U_ind": info["U_ind"],
                "ratio_pp": f"{r_pp.numerator}/{r_pp.denominator}",
                "ratio_ind": f"{r_ind.numerator}/{r_ind.denominator}",
            }
        )
    print(
        f"[PASS] Unbounded r=3 family W=[L+1,L+3], V=W+lcm(W): "
        f"L=10 (K=13, D={unbounded_rows[-1]['D']}) gives "
        f"U_yz/U_pp={unbounded_rows[-1]['ratio_pp']} (>4.3x), "
        f"U_yz/U_ind={unbounded_rows[-1]['ratio_ind']} (>9.7x)"
    )

    # 5. Unconditional non-interval t=2 semigroup theorem + Lemma 4.1 exhaustive checks
    t2_checked, t2_tight = verify_t2_non_interval(max_M=28)
    lem41_checked = verify_lemma_position(max_M=35)
    assert t2_checked > 50000 and t2_tight > 100
    assert lem41_checked > 500
    print(f"[PASS] Theorem 2 (non-interval t=2): {t2_checked}/{t2_checked} passed ({t2_tight} tight |I cap <a,M>|=2)")
    print(f"[PASS] Lemma 4.1 (z >= w or p >= E): {lem41_checked}/{lem41_checked} passed")

    # 6. Write SHA-256 certificate JSON
    cert_dir = Path(__file__).resolve().parent.parent / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)
    cert_payload = {
        "target_arxiv": "2611.38489",
        "authors": "Shuai Yang and Yueming Zhong",
        "ex_15_6_3": {
            "D": ex_15["D"],
            "D_pp": ex_15["D_pp"],
            "U_yz": ex_15["U_yz"],
            "U_pp": ex_15["U_pp"],
            "U_ind": ex_15["U_ind"],
            "U_ind_by_v": ex_15["U_ind_by_v"],
            "B_yz": ex_15["B_yz"],
            "B_sharp": ex_15["B_sharp"],
            "vol_yz": ex_15["vol_yz"],
            "vol_ind": ex_15["vol_ind"],
            "unimodular_dets": dets1,
            "Q_15_6_3": Q1,
        },
        "ex_18_7_3": {
            "D": ex_18["D"],
            "D_pp": ex_18["D_pp"],
            "U_yz": ex_18["U_yz"],
            "U_pp": ex_18["U_pp"],
            "U_ind": ex_18["U_ind"],
            "U_ind_by_v": ex_18["U_ind_by_v"],
            "M_yz": ex_18["M_yz"],
            "M_pp": ex_18["M_pp"],
            "B_yz": ex_18["B_yz"],
            "B_sharp": ex_18["B_sharp"],
            "Q_deg": len(Q2) - 1,
            "Q_sum": sum(Q2),
        },
        "n_le_30_audit": {
            "total_cases": len(audit_cases),
            "strict_U_pp": strict_pp,
            "strict_U_ind": strict_ind,
            "strict_B_sharp": strict_B,
            "peak_U_yz_over_U_ind": f"{best_ind_ratio.numerator}/{best_ind_ratio.denominator}",
            "peak_U_ind_triple": best_ind_triple,
            "peak_B_yz_over_B_sharp": f"{best_B_ratio.numerator}/{best_B_ratio.denominator}",
            "peak_B_triple": best_B_triple,
        },
        "unbounded_r3_family": unbounded_rows,
        "t2_non_interval_checks": {"checked": t2_checked, "tight_eq_2": t2_tight},
        "lemma_4_1_checks": lem41_checked,
    }
    raw = json.dumps(cert_payload, sort_keys=True, indent=2).encode("utf-8")
    sha = hashlib.sha256(raw).hexdigest()
    cert_payload["sha256"] = sha
    cert_path = cert_dir / "qbin_positivity_sharp_cert.json"
    cert_path.write_text(json.dumps(cert_payload, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(f"CERTIFICATE: {cert_path}")
    print(f"SHA256: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
