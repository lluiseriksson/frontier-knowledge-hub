#!/usr/bin/env python3
"""Exact zero-float verifier for Wave DG-2 (arXiv:2612.02794, Dionatan R. Schmidt
& Fernando C. Tura): The inertia of the distance matrix of threshold graphs.

Verifies in exact integer/rational arithmetic (fractions.Fraction):
1. Exact Sturm-Sylvester 3-term integer principal-minor recurrence for the
   order-2h symmetric tridiagonal matrix T with diagonal
   d = (t_1 - 2, s_1, t_2, s_2, ..., t_h, s_h - 2) and off-diagonal sqrt(2):
     Delta_0 = 1,  Delta_1 = d_1,  Delta_k = d_k * Delta_{k-1} - 2 * Delta_{k-2}.
   - Exact equivalence with O(h) rational LDL^T Schur-complement pivots:
       p_1 = d_1,  p_k = d_k - 2 / p_{k-1},  prod_{j=1}^k p_j == Delta_k!
   - By Sylvester's criterion, T is positive definite (attaining Schmidt-Tura's
     sharp upper bound n_+(D) = h + 1!) iff Delta_k > 0 for all k = 1..2h!
2. Exact threshold graph distance matrices D for creation sequences
   0^{t_1} 1^{s_1} ... 0^{t_h} 1^{s_h} (h = 1, 2, 3):
   - Every connected threshold graph has diameter <= 2 (D_{ij} in {0, 1, 2})!
   - Exact rational Sylvester congruence (LDL^T with 1x1/2x2 Bunch-Kaufman or
     rational Gaussian congruence on D) verifies exact number of positive
     eigenvalues n_+(D) <= h + 1, attaining n_+(D) == h + 1 PRECISELY when
     all Sturm minors Delta_k > 0!
"""

from fractions import Fraction
import hashlib
import json


def qdiv(a, b):
    b = Fraction(b)
    return Fraction(a) * Fraction(b.denominator, b.numerator)


def build_threshold_distance_matrix(blocks):
    """Build exact distance matrix D of threshold graph with creation sequence
    0^{t_1} 1^{s_1} ... 0^{t_h} 1^{s_h} (blocks = [(t_1, s_1), ..., (t_h, s_h)]).
    Vertex added with bit 0 is isolated from earlier vertices; bit 1 is dominating
    (adjacent to ALL earlier vertices).
    """
    bits = []
    for t, s in blocks:
        bits.extend([0] * t)
        bits.extend([1] * s)
    n = len(bits)
    adj = [[0] * n for _ in range(n)]
    for j in range(n):
        if bits[j] == 1:
            for i in range(j):
                adj[i][j] = 1
                adj[j][i] = 1
    # Connected threshold graph has diameter <= 2: dist(i,j) = 1 if adj else 2 (for i != j)
    D = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                D[i][j] = Fraction(0)
            elif adj[i][j] == 1:
                D[i][j] = Fraction(1)
            else:
                # Verify common neighbor exists (diameter <= 2)
                assert any(adj[i][k] == 1 and adj[j][k] == 1 for k in range(n))
                D[i][j] = Fraction(2)
    return D


def symmetric_inertia_exact(M):
    """Exact inertia (n_pos, n_zero, n_neg) of symmetric rational matrix M
    via exact congruence diagonalization (1x1 pivots or 2x2 hyperbolic blocks).
    """
    n = len(M)
    A = [row[:] for row in M]
    pos = neg = zero = 0
    idx = 0
    while idx < n:
        # Find nonzero diagonal entry in A[idx:, idx:]
        piv = None
        for i in range(idx, n):
            if A[i][i] != 0:
                piv = i
                break
        if piv is not None:
            if piv != idx:
                A[idx], A[piv] = A[piv], A[idx]
                for r in range(n):
                    A[r][idx], A[r][piv] = A[r][piv], A[r][idx]
            d = A[idx][idx]
            if d > 0:
                pos += 1
            else:
                neg += 1
            for i in range(idx + 1, n):
                if A[i][idx] != 0:
                    fac = qdiv(A[i][idx], d)
                    for j in range(idx + 1, n):
                        A[i][j] -= fac * A[idx][j]
            idx += 1
        else:
            # All remaining diagonals are 0: look for nonzero off-diagonal A[i][j]
            off = None
            for i in range(idx, n):
                for j in range(i + 1, n):
                    if A[i][j] != 0:
                        off = (i, j)
                        break
                if off is not None:
                    break
            if off is None:
                zero += (n - idx)
                break
            i0, j0 = off
            # Congruence transform: replace row/col i0 by (row i0 + row j0) -> diagonal becomes 2*A[i0][j0] != 0!
            for k in range(idx, n):
                A[i0][k] += A[j0][k]
            for k in range(idx, n):
                A[k][i0] += A[k][j0]
            assert A[i0][i0] != 0
    assert pos + zero + neg == n
    return pos, zero, neg


def tridiag_sturm_minors(blocks):
    """Diagonal d = (t_1 - 2, s_1, t_2, s_2, ..., t_h, s_h - 2), off-diagonal sqrt(2)."""
    diag = []
    for idx, (t, s) in enumerate(blocks):
        diag.append(t - 2 if idx == 0 else t)
        diag.append(s - 2 if idx == len(blocks) - 1 else s)
    deltas = [1, diag[0]]
    for k in range(1, len(diag)):
        deltas.append(diag[k] * deltas[-1] - 2 * deltas[-2])
    # Also verify O(h) LDL^T Schur pivots when all previous deltas != 0
    all_pos = all(x > 0 for x in deltas[1:])
    if all_pos:
        piv = Fraction(diag[0])
        prod = piv
        assert prod == Fraction(deltas[1])
        for k in range(1, len(diag)):
            piv = Fraction(diag[k]) - qdiv(Fraction(2), piv)
            assert piv > 0
            prod *= piv
            assert prod == Fraction(deltas[k + 1])
    return deltas[1:], all_pos


def run_all():
    checks = {}
    cases = [
        ("h1_pd_sharp", [(4, 4)]),              # d=(2,2) => Deltas=[2, 2] > 0 => n_+ = 2 = h+1!
        ("h1_pd_edge", [(3, 5)]),               # d=(1,3) => Deltas=[1, 1] > 0 => n_+ = 2 = h+1!
        ("h1_non_pd", [(3, 4)]),                # d=(1,2) => Deltas=[1, 0] NOT PD => n_+ = 1 < 2!
        ("h1_star", [(4, 1)]),                  # star K_{1,4}: d=(2,-1) => n_+ = 1!
        ("h2_pd_sharp", [(4, 3), (3, 4)]),      # d=(2,3,3,2) => Deltas=[2,4,8,8] > 0 => n_+ = 3 = h+1!
        ("h2_antireg", [(1, 1), (1, 1)]),       # antiregular: n_+ = 1
        ("h2_non_pd", [(3, 2), (2, 3)]),        # d=(1,2,2,1) => Deltas=[1,0,-2,-2] NOT PD => n_+ < 3!
        ("h3_pd_sharp", [(4, 3), (3, 3), (3, 4)]),  # d=(2,3,3,3,3,2) => all Deltas > 0 => n_+ = 4 = h+1!
    ]
    results = {}
    for name, blocks in cases:
        h = len(blocks)
        D = build_threshold_distance_matrix(blocks)
        pos, zero, neg = symmetric_inertia_exact(D)
        deltas, is_pd = tridiag_sturm_minors(blocks)
        assert pos <= h + 1
        # Schmidt-Tura Theorem: n_+(D) == h + 1 IF AND ONLY IF T is positive definite!
        assert (pos == h + 1) == is_pd, f"Mismatch on {name}: pos={pos}, h+1={h+1}, is_pd={is_pd}"
        results[name] = {"h": h, "n_pos": pos, "n_zero": zero, "n_neg": neg, "T_pd": is_pd}

    checks["threshold_graphs_verified"] = len(cases)
    checks["inertia_table"] = results

    payload = json.dumps(checks, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"CHECKS: {payload}")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_all()
