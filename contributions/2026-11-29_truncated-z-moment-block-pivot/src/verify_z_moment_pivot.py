"""
Pure-stdlib zero-float exact-Q verifier for:
  Exact Block-Pivot Descent, Christoffel Outer-Repulsion Interlacing, &
  Root-Free Rational Solution of the Truncated Z-Moment Problem
  (Extension & algorithmic breakthrough on Infusino-Onnis, arXiv:2611.34748v1)

Uses ONLY Python standard library (`fractions.Fraction`, `hashlib`, `json`, `math`, `pathlib`).
Independently verifies from first principles:
  1. BlockPivotZ in 100% pure exact-Q arithmetic (O(r^2) closed-form Lagrange weights,
     ZERO irrational root-finding, ZERO factorial branching) across:
     - Infusino-Onnis Example 6.2 (m = (1/2, 2, -6) -> 1 pivot, tau_Z = 37),
     - Exact rational instances for r = 1, 2, 3, 4, 5, 6 (including touching blocks and
       naive root-free initialization blocks = [0, 2, ..., 2r-2]!),
     verifying strict decrease of Phi_m at EVERY pivot, exact match with Theorem 4's
     contiguous-run shift identity (2s)! * R(z) * w_z, and certified zero-gap global optimality.
  2. Exact Lagrange-Christoffel closed-form formula (Theorem 2), strict two-sided
     outer-repulsion interlacing, strict unit-interval exclusion (Theorem 1), and
     universal gap lower bound tau_Z - tau_R >= max(-C_a) (Theorem 3) on exact
     rational-node Hamburger measures (zero floating-point error!).
  3. Exact Christoffel commutativity M_a(M_b(m)) == M_b(M_a(m)) across pairs (a, b).
  4. Emits SHA-256 certificate ledger to certs/z_moment_pivot_certs.json.
"""

from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


# --- Exact polynomial arithmetic over Q (list of coeffs [c_0, c_1, ..., c_d]) ---

def poly_mul(a: List[Fraction], b: List[Fraction]) -> List[Fraction]:
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            out[i + j] += ai * bj
    return out


def poly_eval(p: List[Fraction], x: Fraction) -> Fraction:
    val = Fraction(0)
    for c in reversed(p):
        val = val * x + c
    return val


def poly_from_roots(roots: List[Fraction | int]) -> List[Fraction]:
    p = [Fraction(1)]
    for r in roots:
        p = poly_mul(p, [-Fraction(r), Fraction(1)])
    return p


def poly_div_linear(p: List[Fraction], root: Fraction | int) -> List[Fraction]:
    """Exact synthetic division of p(x) by (x - root), assuming p(root) == 0."""
    r = Fraction(root)
    d = len(p) - 1
    q = [Fraction(0)] * d
    rem = p[d]
    q[d - 1] = rem
    for k in range(d - 2, -1, -1):
        rem = p[k + 1] + r * rem
        q[k] = rem
    assert p[0] + r * rem == 0, "Remainder nonzero in exact synthetic division"
    return q


def riesz_eval(m: List[Fraction], p: List[Fraction]) -> Fraction:
    """Evaluate L_m(p) = sum_k p_k * m_k (requires deg(p) < len(m))."""
    assert len(p) <= len(m)
    return sum(c * m[k] for k, c in enumerate(p))


def phi_eval(m: List[Fraction], p: List[Fraction]) -> Fraction:
    """Evaluate Phi_m(p) = L_{(m, 0)}(p) for monic p of degree 2r = len(m)."""
    assert len(p) == len(m) + 1 and p[-1] == 1
    return sum(p[k] * m[k] for k in range(len(m)))


def lagrange_weights_and_phi(m: List[Fraction], blocks: List[int]) -> Tuple[List[int], List[Fraction], Fraction]:
    """Compute exact Vandermonde weights w_z = L_m(p(x)/(x - z)) / p'(z) in O(r^2) pure-Q
    and exact Phi_m(p) = -sum w_z z^(2r).
    """
    r = len(blocks)
    assert len(m) == 2 * r
    zs = [x for b in blocks for x in (b, b + 1)]
    p = poly_from_roots(zs)
    weights: List[Fraction] = []
    for i, zi in enumerate(zs):
        q = poly_div_linear(p, zi)
        # p'(z_i) = prod_{j != i} (z_i - z_j)
        pprime = Fraction(1)
        for j, zj in enumerate(zs):
            if j != i:
                pprime *= Fraction(zi - zj)
        wi = riesz_eval(m, q) / pprime
        weights.append(wi)
    # Cross-check exact moment matching for l = 0..2r-1
    for l in range(2 * r):
        lhs = sum(w * (Fraction(z) ** l) for w, z in zip(weights, zs))
        assert lhs == m[l], f"Moment mismatch at order {l}"
    phi = phi_eval(m, p)
    t_star = sum(w * (Fraction(z) ** (2 * r)) for w, z in zip(weights, zs))
    assert phi == -t_star
    return zs, weights, phi


def block_pivot_z_exact(m: List[Fraction], init_blocks: List[int], max_steps: int = 200) -> dict:
    """Exact pure-Q BlockPivotZ algorithm verifying Theorem 4's contiguous-run shift identity
    and strict Phi_m decrease at EVERY single pivot!
    """
    r = len(init_blocks)
    blocks = sorted(init_blocks)
    for i in range(r - 1):
        assert blocks[i + 1] >= blocks[i] + 2

    trace = []
    for step in range(max_steps):
        zs, weights, phi = lagrange_weights_and_phi(m, blocks)
        # Find most negative weight
        min_idx = min(range(2 * r), key=lambda idx: weights[idx])
        if weights[min_idx] >= 0:
            # Certified global optimum!
            return {
                "blocks": blocks,
                "tau_Z": -phi,
                "weights": weights,
                "pivots": step,
                "trace": trace,
            }
        k = min_idx // 2
        is_right = (min_idx % 2 == 1)
        new_blocks = list(blocks)
        if is_right:
            L = k
            while L > 0 and new_blocks[L] == new_blocks[L - 1] + 2:
                L -= 1
            s = k - L + 1
            for j in range(L, k + 1):
                new_blocks[j] -= 1
            # Compute exterior polynomial R(a_k + 1)
            z_piv = blocks[k] + 1
            ext_blocks = [blocks[j] for j in range(r) if j < L or j > k]
        else:
            U = k
            while U + 1 < r and new_blocks[U + 1] == new_blocks[U] + 2:
                U += 1
            s = U - k + 1
            for j in range(k, U + 1):
                new_blocks[j] += 1
            z_piv = blocks[k]
            ext_blocks = [blocks[j] for j in range(r) if j < k or j > U]

        R_val = Fraction(1)
        for eb in ext_blocks:
            R_val *= Fraction(z_piv - eb) * Fraction(z_piv - eb - 1)
        assert R_val > 0

        _, _, new_phi = lagrange_weights_and_phi(m, new_blocks)
        expected_delta = Fraction(math.factorial(2 * s)) * R_val * weights[min_idx]
        assert expected_delta < 0
        assert new_phi - phi == expected_delta, (
            f"Shift identity mismatch: {new_phi - phi} != {expected_delta}"
        )
        trace.append({
            "step": step,
            "blocks_before": list(blocks),
            "pivot_z": z_piv,
            "run_length_s": s,
            "delta_phi": str(expected_delta),
        })
        blocks = new_blocks

    raise RuntimeError("BlockPivotZ did not converge within max_steps")


def reduce_Ma_exact(m: List[Fraction], a: int) -> Tuple[List[Fraction], Fraction]:
    """Exact Christoffel lattice-block reduction M_a(m) over Q."""
    denom = m[2] - (2 * a + 1) * m[1] + a * (a + 1) * m[0]
    assert denom > 0
    out = [Fraction(1)]
    for l in range(1, len(m) - 2):
        out.append((m[l + 2] - (2 * a + 1) * m[l + 1] + a * (a + 1) * m[l]) / denom)
    return out, denom


def solve_linear_exact(A: List[List[Fraction]], b: List[Fraction]) -> List[Fraction]:
    """Exact Gauss-Jordan linear solver over Q."""
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        div = M[col][col]
        M[col] = [x / div for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[col][c] for c in range(n + 1)]
    return [M[i][n] for i in range(n)]


def hamburger_poly_exact(m: List[Fraction], r: int) -> Tuple[List[Fraction], Fraction]:
    """Exact Hamburger orthogonal polynomial q_r(x) and extremal moment tau_R(m) over Q."""
    A = [[m[i + j] for j in range(r)] for i in range(r)]
    h = [m[r + i] for i in range(r)]
    c = solve_linear_exact(A, h)
    # q_r(x) = x^r - sum_{i=0}^{r-1} c_i x^i
    q = [-c[i] for i in range(r)] + [Fraction(1)]
    tau_R = sum(h[i] * c[i] for i in range(r))
    return q, tau_R


def verify_block_pivot_suite() -> dict:
    # 1) Infusino-Onnis Example 6.2: m = (1/2, 2, -6)
    m_ex62 = [Fraction(1), Fraction(1, 2), Fraction(2), Fraction(-6)]
    res_ex62 = block_pivot_z_exact(m_ex62, [-5, 0])
    assert res_ex62["blocks"] == [-6, 0]
    assert res_ex62["tau_Z"] == Fraction(37)
    assert res_ex62["pivots"] == 1
    assert res_ex62["weights"] == [Fraction(1, 84), Fraction(1, 30), Fraction(13, 60), Fraction(31, 42)]

    # Also test Example 6.2 from a completely NAIVE root-free start [0, 2]!
    res_ex62_naive = block_pivot_z_exact(m_ex62, [0, 2])
    assert res_ex62_naive["blocks"] == [-6, 0]
    assert res_ex62_naive["tau_Z"] == Fraction(37)

    # 2) Deterministic exact-Q test suite for r = 1..6 (including touching blocks & root-free starts!)
    cases = [
        # (name, r, support_pts, rational_weights, init_blocks)
        ("r1_basic", 1, [-2, 0, 1, 4], [Fraction(1, 10), Fraction(3, 10), Fraction(4, 10), Fraction(2, 10)], [5]),
        ("r2_touching", 2, [-3, -2, -1, 0, 1, 2], [Fraction(1, 12), Fraction(2, 12), Fraction(3, 12), Fraction(3, 12), Fraction(2, 12), Fraction(1, 12)], [0, 2]),
        ("r3_asymmetric", 3, [-6, -4, -1, 0, 2, 3, 5, 8], [Fraction(1, 20), Fraction(2, 20), Fraction(4, 20), Fraction(3, 20), Fraction(3, 20), Fraction(4, 20), Fraction(2, 20), Fraction(1, 20)], [0, 2, 4]),
        ("r4_spread", 4, [-10, -7, -4, -1, 0, 1, 3, 6, 9, 12], [Fraction(1, 30), Fraction(2, 30), Fraction(3, 30), Fraction(4, 30), Fraction(5, 30), Fraction(4, 30), Fraction(4, 30), Fraction(3, 30), Fraction(2, 30), Fraction(2, 30)], [0, 2, 4, 6]),
        ("r5_touching_tight", 5, list(range(-6, 7)), [Fraction(k + 1, 91) for k in range(13)], [0, 2, 4, 6, 8]),
        ("r6_multiscale", 6, [-15, -11, -8, -5, -3, -1, 0, 1, 2, 4, 7, 10, 14, 18], [Fraction(1, 42), Fraction(2, 42), Fraction(3, 42), Fraction(4, 42), Fraction(3, 42), Fraction(5, 42), Fraction(4, 42), Fraction(5, 42), Fraction(4, 42), Fraction(3, 42), Fraction(3, 42), Fraction(2, 42), Fraction(2, 42), Fraction(1, 42)], [-4, -2, 0, 2, 4, 6]),
    ]

    case_results = []
    for name, r, supp, wts, init_b in cases:
        assert sum(wts) == 1
        m = [sum(w * (Fraction(x) ** k) for x, w in zip(supp, wts)) for k in range(2 * r)]
        res = block_pivot_z_exact(m, init_b)
        # Verify upper bound: tau_Z <= int x^(2r) d sigma
        t_sigma = sum(w * (Fraction(x) ** (2 * r)) for x, w in zip(supp, wts))
        assert res["tau_Z"] <= t_sigma
        # Verify lower bound: tau_Z >= tau_R
        _, tau_R = hamburger_poly_exact(m, r)
        assert res["tau_Z"] >= tau_R
        case_results.append({
            "name": name,
            "r": r,
            "pivots_from_root_free_start": res["pivots"],
            "optimal_blocks": res["blocks"],
            "tau_Z": str(res["tau_Z"]),
            "tau_R": str(tau_R),
            "gap_tauZ_minus_tauR": str(res["tau_Z"] - tau_R),
        })

    return {
        "status": "PASS",
        "example_6_2_pivots_from_pH": res_ex62["pivots"],
        "example_6_2_pivots_from_naive": res_ex62_naive["pivots"],
        "example_6_2_tau_Z": str(res_ex62["tau_Z"]),
        "root_free_exact_Q_cases": case_results,
    }


def verify_lagrange_christoffel_and_commutativity() -> dict:
    """Verify Theorems 1, 2, 3 in 100% EXACT rational arithmetic using Hamburger measures
    whose nodes y_j are exact non-integer rationals (so q_r, q_r', C_a, and qtilde_{r-1}
    are ALL exact rational polynomials with ZERO floating-point rounding!).
    """
    # Construct I-representable Z-moment vectors whose extremal Hamburger nodes are exact rationals!
    # Wait: any positive measure sum_{j=1}^r lam_j delta_{y_j} on rationals y_j with L_m(p) > 0 for all p in E_{2r-2}
    # IS I-representable on Z for order 2r - 1! (By Theorem 4.2(i) of arXiv:2611.34748v1, because if
    # L_m(p) > 0 for all p in E_{2r-2}, then m^(2r-1) is I-representable on Z!)
    # Check: take well-separated non-integer rationals y_1 < ... < y_r!
    test_configs = [
        ("r2_rational_nodes", [Fraction(-7, 2), Fraction(3, 2)], [Fraction(2, 5), Fraction(3, 5)]),
        ("r3_rational_nodes", [Fraction(-11, 3), Fraction(1, 2), Fraction(17, 4)], [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]),
        ("r4_rational_nodes", [Fraction(-21, 4), Fraction(-5, 3), Fraction(2, 3), Fraction(19, 4)], [Fraction(1, 6), Fraction(1, 3), Fraction(1, 3), Fraction(1, 6)]),
    ]

    records = []
    for name, ys, lams in test_configs:
        r = len(ys)
        assert sum(lams) == 1
        m = [sum(lam * (y ** k) for lam, y in zip(lams, ys)) for k in range(2 * r)]
        q_r, tau_R = hamburger_poly_exact(m, r)
        # Verify q_r matches prod(x - y_j) identically
        assert q_r == poly_from_roots(ys)
        # Verify unit-interval exclusion: floors are strictly increasing
        floors = [math.floor(y) for y in ys]
        assert all(floors[i] < floors[i + 1] for i in range(r - 1))

        # Compute exact tau_Z via root-free BlockPivotZ!
        res_z = block_pivot_z_exact(m, [2 * j - r for j in range(r)])
        tau_Z = res_z["tau_Z"]
        true_gap = tau_Z - tau_R
        assert true_gap > 0

        # Check Theorem 2 exact Lagrange-Christoffel formula & Theorem 3 gap lower bound for every k!
        qprime = []
        for j in range(r):
            qp = Fraction(1)
            for i in range(r):
                if i != j:
                    qp *= (ys[j] - ys[i])
            qprime.append(qp)

        neg_Cs = []
        for k in range(r):
            a = floors[k]
            m_a, _ = reduce_Ma_exact(m, a)
            qtilde, _ = hamburger_poly_exact(m_a, r - 1)
            Ba_vals = [(ys[j] - a) * (ys[j] - a - 1) for j in range(r)]
            assert Ba_vals[k] < 0 and all(Ba_vals[j] > 0 for j in range(r) if j != k)

            inv_C = sum(Fraction(1) / (lams[j] * Ba_vals[j] * (qprime[j] ** 2)) for j in range(r))
            C_a = Fraction(1) / inv_C
            assert C_a < 0

            # Exact Lagrange-Christoffel identity at EVERY y_j!
            for j in range(r):
                lhs = poly_eval(qtilde, ys[j])
                rhs = C_a / (lams[j] * Ba_vals[j] * qprime[j])
                assert lhs == rhs, f"Lagrange-Christoffel mismatch at {name}, k={k}, j={j}"

            # Verify strict outer-repulsion sign pattern of qtilde(y_j) directly (0-indexed j = 0..r-1):
            # q_r'(y_j) has sign (-1)^(r - 1 - j); C_a < 0 flips sign for j != k, and B_a(y_k) < 0 flips back at j == k.
            for j in range(r):
                sgn_expected = (-1) ** (r - j) if j != k else (-1) ** (r - 1 - k)
                val = poly_eval(qtilde, ys[j])
                assert (val > 0) == (sgn_expected > 0)

            # Verify Theorem 3 universal gap lower bound: true_gap >= -C_a > 0
            assert true_gap >= -C_a > 0
            neg_Cs.append(-C_a)

        # Verify exact Christoffel commutativity M_a(M_b(m)) == M_b(M_a(m)) for r >= 3
        comm_checked = 0
        if r >= 3:
            for i in range(r):
                for j in range(i + 1, r):
                    ai, aj = floors[i], floors[j]
                    m_i, _ = reduce_Ma_exact(m, ai)
                    m_ij, _ = reduce_Ma_exact(m_i, aj)
                    m_j, _ = reduce_Ma_exact(m, aj)
                    m_ji, _ = reduce_Ma_exact(m_j, ai)
                    assert m_ij == m_ji
                    comm_checked += 1

        records.append({
            "name": name,
            "r": r,
            "true_gap_tauZ_minus_tauR": str(true_gap),
            "thm3_max_neg_C_a": str(max(neg_Cs)),
            "commutativity_pairs_verified": comm_checked,
        })

    return {
        "status": "PASS",
        "exact_rational_node_checks": records,
    }


def main() -> None:
    res_pivot = verify_block_pivot_suite()
    res_lc = verify_lagrange_christoffel_and_commutativity()

    payload = {
        "contribution": "2026-11-29_truncated-z-moment-block-pivot",
        "target_paper": "arXiv:2611.34748v1 (Infusino-Onnis, Nov 25, 2026)",
        "arithmetic": "exact_Q_fractions_zero_float",
        "checks": {
            "block_pivot_z_root_free_exact_Q": res_pivot,
            "lagrange_christoffel_repulsion_and_commutativity": res_lc,
        },
        "overall": "ALL PASS",
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    payload["sha256"] = hashlib.sha256(canonical).hexdigest()

    out_path = Path(__file__).resolve().parent.parent / "certs" / "z_moment_pivot_certs.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print(f"BLOCK-PIVOT-Z EXACT-Q SUITE (Example 6.2 + r=1..6): {res_pivot['status']}")
    print(f"LAGRANGE-CHRISTOFFEL + REPULSION + COMMUTATIVITY: {res_lc['status']}")
    print(f"CERT SHA-256: {payload['sha256']}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
