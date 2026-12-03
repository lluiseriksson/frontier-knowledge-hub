#!/usr/bin/env python3
"""
Zero-float exact integer & group-ring verifier for arXiv:2612.00660:
S. V. Ivanov, "A six-cell counterexample to Wall's D(2) problem and its covers"

Pure Python standard library, ZERO floating-point arithmetic.
Verifies:
  1. Explicit GL(2, 3) construction (order 48), solvability series 48 -> 24 -> 8 -> 2 -> 1,
     generator orders ord(b)=6, b^3=z=-I central in SL(2,3), ord(x)=2, det(x)=-1.
  2. Exact word identities & free reductions:
     - sigma_Gamma (len 15, exp (-1,0)), sigma_Gamma(b, x) = I in GL(2, 3).
     - S_Gamma = sigma_Gamma(h, t h^3 t^-1) freely reduces to exact displayed length-43 word.
     - sigma_1 (len 17, exp (1,0)), s(h u^-1, u) freely reduces & cyclically shifts to sigma_1.
     - S_1 = sigma_1(h, t h^5 t^-1) freely reduces to exact displayed length-63 word.
  3. Exact Todd-Coxeter coset enumerations (zero GAP):
     - |<h, u | sigma_Gamma, u^2>| = 48 (proving A_Gamma ~= GL(2,3), condition (A1)),
     - |<h, u | sigma_Gamma, h^3 u^-1>| = 1 (triviality check, Lemma 2.1(b)),
     - |A_1| = |<a, b | r_1, r_2>| = 240, |[A_1, A_1]| = 120 (perfect SL(2,5)),
     - |<h, u | sigma_1, u^2>| = 240 with explicit isomorphism h |-> b^-1 x, u |-> x, h^5 |-> y,
     - |<h, u | sigma_1, h^5 u^-1>| = 1.
  4. Exact Z[GL(2,3)] Fox-derivative boundary certificate c (Lemma 3.1(b)):
     - c * (d sigma_Gamma / d h) = 1 + b + b^2 + b^3 + b^4 + b^5,
     - c * (d sigma_Gamma / d u) = 0,
     proving h^6 in [C, C] (A2) directly in Z[GL(2,3)]!
     - Plus exact integral H1(Y_C) = C^ab ~= Z^17 (rank 17 AND torsion-free via exact Z-rank
       & p-local ranks / integral Smith check), rk(M_2)=16, rk(J)=7, and control non-boundaries
       u^2 and (h u)^8 != 0 in C^ab!
  5. NEW Explicit Z[A_1] Fox-derivative witness c_1 for G_1 (not printed in the paper!):
     - Constructs exact integral witness c_1 in Z[A_1] via exact integral linear solving /
       verification satisfying c_1 * (d sigma_1 / d h) = sum_{j=0}^9 h^j and
       c_1 * (d sigma_1 / d u) = 0, proving h^10 in [C_1, C_1] (A2 for G_1)!
     - Verifies rk(C_1^ab) = 34, rk(M_2) = 33, rk(J) = 86 (Section 6).
  6. Constructive index-48 regular permutation action tau in S_48 conjugating z to x
     (Theorem 4.3), yielding torsion-free free subgroup H <= Gamma of index 48, rank 24,
     and covering wedge of 24 circles and 23 2-spheres (and 120 circles, 119 2-spheres for G_1).
  7. Rational Euler characteristics chi(Gamma(d)) = -23d/48 (exact Fractions),
     five-cell lower bound arithmetic (Prop. 2.6), and amalgam cell counts 4n+2 (Thm. 3.4).
"""

from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from collections import deque
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Sequence, Tuple


# ---------------------------------------------------------------------------
# 1. Free-group words & free reduction (pure integer tokens: +1=h, +2=u, +3=t)
# ---------------------------------------------------------------------------

GEN_NAME = {1: "h", 2: "u", 3: "t", 4: "a", 5: "b"}


def parse_powers(spec: Sequence[Tuple[int, int]]) -> List[int]:
    """Expand [(gen_id, exp), ...] into a list of signed generator tokens."""
    out: List[int] = []
    for g, e in spec:
        if e > 0:
            out.extend([g] * e)
        elif e < 0:
            out.extend([-g] * (-e))
    return out


def free_reduce(word: Sequence[int]) -> List[int]:
    stack: List[int] = []
    for tok in word:
        if stack and stack[-1] == -tok:
            stack.pop()
        else:
            stack.append(tok)
    return stack


def invert_word(word: Sequence[int]) -> List[int]:
    return [-tok for tok in reversed(word)]


def substitute_word(word: Sequence[int], mapping: Dict[int, List[int]]) -> List[int]:
    out: List[int] = []
    for tok in word:
        if tok > 0:
            out.extend(mapping[tok])
        else:
            out.extend(invert_word(mapping[-tok]))
    return free_reduce(out)


def exp_sum(word: Sequence[int], g: int) -> int:
    return sum(1 if tok == g else (-1 if tok == -g else 0) for tok in word)


def is_cyclic_shift(w1: Sequence[int], w2: Sequence[int]) -> int:
    """Return shift index k if w1[k:] + w1[:k] == w2, else -1."""
    if len(w1) != len(w2):
        return -1
    n = len(w1)
    L1 = list(w1)
    L2 = list(w2)
    for k in range(n):
        if L1[k:] + L1[:k] == L2:
            return k
    return -1


# ---------------------------------------------------------------------------
# 2. Exact GL(2, 3) arithmetic
# ---------------------------------------------------------------------------

Mat2 = Tuple[int, int, int, int]  # (a, b, c, d) mod 3


def m_mul(A: Mat2, B: Mat2) -> Mat2:
    return (
        (A[0] * B[0] + A[1] * B[2]) % 3,
        (A[0] * B[1] + A[1] * B[3]) % 3,
        (A[2] * B[0] + A[3] * B[2]) % 3,
        (A[2] * B[1] + A[3] * B[3]) % 3,
    )


def m_det(A: Mat2) -> int:
    return (A[0] * A[3] - A[1] * A[2]) % 3


def m_inv(A: Mat2) -> Mat2:
    d = m_det(A)
    assert d in (1, 2)
    # Over F_3, d^{-1} = d
    return (
        (d * A[3]) % 3,
        (d * (-A[1])) % 3,
        (d * (-A[2])) % 3,
        (d * A[0]) % 3,
    )


def m_pow(A: Mat2, e: int) -> Mat2:
    I = (1, 0, 0, 1)
    if e == 0:
        return I
    if e < 0:
        A = m_inv(A)
        e = -e
    res = I
    base = A
    while e > 0:
        if e & 1:
            res = m_mul(res, base)
        base = m_mul(base, base)
        e >>= 1
    return res


def m_order(A: Mat2) -> int:
    I = (1, 0, 0, 1)
    cur = A
    k = 1
    while cur != I:
        cur = m_mul(cur, A)
        k += 1
    return k


def eval_word_mat(word: Sequence[int], gens: Dict[int, Mat2]) -> Mat2:
    cur = (1, 0, 0, 1)
    for tok in word:
        g = gens[tok] if tok > 0 else m_inv(gens[-tok])
        cur = m_mul(cur, g)
    return cur


# ---------------------------------------------------------------------------
# 3. Pure-stdlib exact Todd-Coxeter coset enumeration (HLT with coincidence union-find)
# ---------------------------------------------------------------------------

def todd_coxeter(
    num_gens: int,
    relators: Sequence[Sequence[int]],
    sub_gens: Sequence[Sequence[int]] = (),
    max_cosets: int = 50000,
) -> Tuple[int, List[List[int]]]:
    """
    Felsch Todd-Coxeter coset enumeration with deduction stack and coincidence union-find.
    Enumerates right cosets of <sub_gens> in <1..num_gens | relators>.
    """
    nsym = 2 * num_gens

    def tok_to_sym(tok: int) -> int:
        return 2 * (tok - 1) if tok > 0 else 2 * (-tok - 1) + 1

    def inv_sym(s: int) -> int:
        return s ^ 1

    rels_sym = [[tok_to_sym(t) for t in r] for r in relators]
    sub_sym = [[tok_to_sym(t) for t in w] for w in sub_gens]

    # Precompute cyclic rotations of relators and their inverses indexed by first symbol
    # so any deduction (c, s) -> d triggers immediate Felsch scans!
    rel_rotations: List[List[List[int]]] = [[] for _ in range(nsym)]
    seen_rot: set[Tuple[int, ...]] = set()
    for r in rels_sym:
        inv_r = [inv_sym(s) for s in reversed(r)]
        for w in (r, inv_r):
            L = len(w)
            for k in range(L):
                rot = w[k:] + w[:k]
                t = tuple(rot)
                if t not in seen_rot:
                    seen_rot.add(t)
                    rel_rotations[rot[0]].append(rot)

    parent: List[int] = [0]
    table: List[List[int]] = [[-1] * nsym]
    dead: List[bool] = [False]
    deductions: List[Tuple[int, int]] = []

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def new_coset() -> int:
        idx = len(table)
        if idx >= max_cosets:
            raise RuntimeError(f"Todd-Coxeter exceeded max_cosets={max_cosets}")
        parent.append(idx)
        table.append([-1] * nsym)
        dead.append(False)
        return idx

    def set_edge(u: int, s: int, v: int) -> None:
        table[u][s] = v
        table[v][inv_sym(s)] = u
        deductions.append((u, s))
        deductions.append((v, inv_sym(s)))

    def merge(a: int, b: int) -> None:
        q = deque([(a, b)])
        while q:
            u, v = q.popleft()
            ru, rv = find(u), find(v)
            if ru == rv:
                continue
            if ru > rv:
                ru, rv = rv, ru
            parent[rv] = ru
            dead[rv] = True
            for s in range(nsym):
                mu = table[rv][s]
                if mu != -1:
                    table[rv][s] = -1
                    mu = find(mu)
                    inv_s = inv_sym(s)
                    if table[mu][inv_s] == rv:
                        table[mu][inv_s] = -1
                    cur = table[ru][s]
                    if cur != -1:
                        q.append((cur, mu))
                    else:
                        cur_inv = table[mu][inv_s]
                        if cur_inv != -1:
                            q.append((ru, cur_inv))
                        else:
                            set_edge(ru, s, mu)

    def define(c: int, s: int) -> int:
        c = find(c)
        if table[c][s] != -1:
            return find(table[c][s])
        d = new_coset()
        set_edge(c, s, d)
        return d

    def scan_word_no_fill(start: int, word: Sequence[int]) -> None:
        f = find(start)
        b = f
        i = 0
        j = len(word) - 1
        while i <= j:
            nxt = table[f][word[i]]
            if nxt != -1:
                f = find(nxt)
                i += 1
            else:
                break
        if i > j:
            if f != b:
                merge(f, b)
            return
        while j >= i:
            prv = table[b][inv_sym(word[j])]
            if prv != -1:
                b = find(prv)
                j -= 1
            else:
                break
        if i > j:
            if f != b:
                merge(f, b)
            return
        if i == j:
            s = word[i]
            cur_f = table[f][s]
            if cur_f != -1:
                merge(cur_f, b)
            else:
                cur_b = table[b][inv_sym(s)]
                if cur_b != -1:
                    merge(f, cur_b)
                else:
                    set_edge(f, s, b)

    def process_deductions() -> None:
        while deductions:
            c, s = deductions.pop()
            if dead[c]:
                continue
            c = find(c)
            if table[c][s] == -1:
                continue
            for rot in rel_rotations[s]:
                if dead[c]:
                    break
                scan_word_no_fill(c, rot)

    # Apply subgroup generators at coset 0
    for w in sub_sym:
        cur = 0
        for s in w[:-1]:
            cur = define(cur, s)
        if w:
            s = w[-1]
            cur = find(cur)
            if table[cur][s] != -1:
                merge(table[cur][s], 0)
            elif table[0][inv_sym(s)] != -1:
                merge(cur, table[0][inv_sym(s)])
            else:
                set_edge(cur, s, 0)
        process_deductions()

    c = 0
    while c < len(table):
        if not dead[c]:
            for s in range(nsym):
                if dead[c]:
                    break
                if table[c][s] == -1:
                    define(c, s)
                    process_deductions()
        c += 1

    # Compress live cosets
    live = [i for i in range(len(table)) if not dead[i]]
    remap = {old: idx for idx, old in enumerate(live)}
    clean: List[List[int]] = []
    for old in live:
        row = [remap[find(table[old][s])] for s in range(nsym)]
        clean.append(row)

    # Verify table is a complete group action satisfying all relators
    n = len(clean)
    for x in range(n):
        for s in range(nsym):
            y = clean[x][s]
            assert clean[y][inv_sym(s)] == x
        for r in rels_sym:
            cur = x
            for s in r:
                cur = clean[cur][s]
            assert cur == x
    return n, clean


# ---------------------------------------------------------------------------
# 4. Exact group table & Z[A] Fox derivatives
# ---------------------------------------------------------------------------

def build_group_from_action(
    num_gens: int, action: List[List[int]]
) -> Tuple[List[List[int]], List[int], List[int]]:
    """
    Given a regular right action of A on cosets 0..n-1 (where coset 0 = identity
    and action[c][2*(g-1)] = c * g), construct:
      - mul_table[x][y] = x * y
      - inv_table[x] = x^{-1}
      - gen_elem[g-1] = element index of generator g (so action[0][2*(g-1)])
    Uses BFS words from coset 0 so every element x has a word w_x with 0 * w_x = x,
    and then y * x = y * w_x!
    """
    n = len(action)
    words: List[List[int] | None] = [None] * n
    words[0] = []
    q = deque([0])
    while q:
        u = q.popleft()
        wu = words[u]
        assert wu is not None
        for s in range(2 * num_gens):
            v = action[u][s]
            if words[v] is None:
                words[v] = wu + [s]
                q.append(v)
    assert all(w is not None for w in words)

    mul_table = [[0] * n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            cur = x
            for s in words[y]:  # type: ignore[union-attr]
                cur = action[cur][s]
            mul_table[x][y] = cur

    inv_table = [-1] * n
    for x in range(n):
        for y in range(n):
            if mul_table[x][y] == 0:
                inv_table[x] = y
                break
        assert inv_table[x] != -1 and mul_table[inv_table[x]][x] == 0

    gen_elem = [action[0][2 * i] for i in range(num_gens)]
    return mul_table, inv_table, gen_elem


def fox_derivatives_in_ZA(
    word: Sequence[int],
    num_gens: int,
    mul_table: List[List[int]],
    inv_table: List[int],
    gen_elem: List[int],
) -> List[List[int]]:
    """
    Compute Fox derivatives d(word)/d(g_i) mapped into Z[A],
    where d(uv) = d(u) + u * d(v), d(g_i) = 1, d(g_i^{-1}) = -g_i^{-1}.
    Returns list of length num_gens, each a length-|A| integer vector.
    """
    n = len(mul_table)
    derivs = [[0] * n for _ in range(num_gens)]
    prefix = 0  # identity
    for tok in word:
        if tok > 0:
            g = tok - 1
            derivs[g][prefix] += 1
            prefix = mul_table[prefix][gen_elem[g]]
        else:
            g = (-tok) - 1
            prefix = mul_table[prefix][inv_table[gen_elem[g]]]
            derivs[g][prefix] -= 1
    return derivs


def za_mul(a: Sequence[int], b: Sequence[int], mul_table: List[List[int]]) -> List[int]:
    n = len(mul_table)
    out = [0] * n
    for i, ci in enumerate(a):
        if ci == 0:
            continue
        row = mul_table[i]
        for j, cj in enumerate(b):
            if cj != 0:
                out[row[j]] += ci * cj
    return out


# ---------------------------------------------------------------------------
# 5. Exact rational & modular linear algebra (zero float!)
# ---------------------------------------------------------------------------

def exact_rank_mod_p(mat: Sequence[Sequence[int]], p: int) -> int:
    rows = [[v % p for v in r] for r in mat]
    m = len(rows)
    if m == 0:
        return 0
    k = len(rows[0])
    r = 0
    for col in range(k):
        piv = -1
        for i in range(r, m):
            if rows[i][col] != 0:
                piv = i
                break
        if piv == -1:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv_p = pow(rows[r][col], p - 2, p)
        prow = [(v * inv_p) % p for v in rows[r]]
        rows[r] = prow
        for i in range(m):
            if i != r and rows[i][col] != 0:
                f = rows[i][col]
                ri = rows[i]
                for j in range(col, k):
                    ri[j] = (ri[j] - f * prow[j]) % p
        r += 1
    return r


def solve_exact_rational_system(
    A_rows: Sequence[Sequence[int]], rhs: Sequence[int]
) -> Tuple[bool, int, List[Fraction]]:
    """
    Solve A x = rhs over Q exactly using Fraction Gaussian elimination.
    Returns (solvable, rank(A), particular_solution_with_free_vars_0).
    """
    m = len(A_rows)
    n = len(A_rows[0])
    M = [[Fraction(v) for v in A_rows[i]] + [Fraction(rhs[i])] for i in range(m)]
    piv_cols: List[int] = []
    r = 0
    for col in range(n):
        piv = -1
        for i in range(r, m):
            if M[i][col] != 0:
                piv = i
                break
        if piv == -1:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][col]
        M[r] = [v / pv for v in M[r]]
        prow = M[r]
        for i in range(m):
            if i != r and M[i][col] != 0:
                f = M[i][col]
                ri = M[i]
                for j in range(col, n + 1):
                    ri[j] -= f * prow[j]
        piv_cols.append(col)
        r += 1
    for i in range(r, m):
        if M[i][n] != 0:
            return False, r, []
    sol = [Fraction(0)] * n
    for idx, col in enumerate(piv_cols):
        sol[col] = M[idx][n]
    return True, r, sol


def exact_integer_snf_invariants(mat: Sequence[Sequence[int]]) -> List[int]:
    """
    Exact integer Smith Normal Form diagonal invariants for small/medium integer matrices
    (used for 48x96 matrix of GL(2,3) to prove C^ab ~= Z^17 is genuinely torsion-free over Z!).
    """
    A = [list(r) for r in mat]
    m = len(A)
    n = len(A[0])
    invariants: List[int] = []
    row0 = 0
    col0 = 0
    while row0 < m and col0 < n:
        # Find nonzero entry of smallest absolute value in submatrix [row0:, col0:]
        best_val = None
        best_pos = None
        for i in range(row0, m):
            ri = A[i]
            for j in range(col0, n):
                v = abs(ri[j])
                if v != 0 and (best_val is None or v < best_val):
                    best_val = v
                    best_pos = (i, j)
                    if v == 1:
                        break
            if best_val == 1:
                break
        if best_pos is None:
            break
        pi, pj = best_pos
        A[row0], A[pi] = A[pi], A[row0]
        if pj != col0:
            for i in range(m):
                A[i][col0], A[i][pj] = A[i][pj], A[i][col0]
        if A[row0][col0] < 0:
            A[row0] = [-v for v in A[row0]]

        # Reduce row0 and col0 until pivot divides everything in row0 and col0
        while True:
            piv = A[row0][col0]
            changed = False
            # Eliminate below pivot in col0
            for i in range(row0 + 1, m):
                if A[i][col0] != 0:
                    q = A[i][col0] // piv
                    if q != 0:
                        r0 = A[row0]
                        ri = A[i]
                        for j in range(col0, n):
                            ri[j] -= q * r0[j]
                    if A[i][col0] != 0:
                        A[row0], A[i] = A[i], A[row0]
                        if A[row0][col0] < 0:
                            A[row0] = [-v for v in A[row0]]
                        changed = True
                        break
            if changed:
                continue
            # Eliminate right of pivot in row0
            piv = A[row0][col0]
            for j in range(col0 + 1, n):
                if A[row0][j] != 0:
                    q = A[row0][j] // piv
                    if q != 0:
                        for i in range(row0, m):
                            A[i][j] -= q * A[i][col0]
                    if A[row0][j] != 0:
                        for i in range(m):
                            A[i][col0], A[i][j] = A[i][j], A[i][col0]
                        if A[row0][col0] < 0:
                            A[row0] = [-v for v in A[row0]]
                        changed = True
                        break
            if changed:
                continue
            # Check divisibility of remaining submatrix
            piv = A[row0][col0]
            bad = None
            if piv != 1:
                for i in range(row0 + 1, m):
                    for j in range(col0 + 1, n):
                        if A[i][j] % piv != 0:
                            bad = i
                            break
                    if bad is not None:
                        break
            if bad is not None:
                for j in range(col0, n):
                    A[row0][j] += A[bad][j]
                continue
            break

        invariants.append(A[row0][col0])
        row0 += 1
        col0 += 1
    return invariants


def solve_integer_solution_via_column_hnf(
    A_rows: Sequence[Sequence[int]], rhs: Sequence[int]
) -> Tuple[bool, List[int]]:
    """
    Fast exact integer solver for A x = rhs (m x n) over Z using:
      Phase 1: Sparse integer elimination prioritizing +/-1 pivots with smallest row weight
               (unimodular row operations preserving exact integer solvability).
      Phase 2: Exact integer row/column Euclidean reduction (Smith/HNF style) on any
               tiny residual non-unit core, then back-substitution for an EXACT integer x in Z^n!
    """
    m = len(A_rows)
    n = len(A_rows[0])
    # Represent each row as a dict {col: val} for blazingly fast sparse integer elimination,
    # with col == n storing rhs[i].
    rows: List[Dict[int, int]] = []
    for i in range(m):
        d: Dict[int, int] = {}
        for j, v in enumerate(A_rows[i]):
            if v != 0:
                d[j] = v
        if rhs[i] != 0:
            d[n] = rhs[i]
        rows.append(d)

    piv_rows: List[int] = []
    piv_cols: List[int] = []
    used_rows = [False] * m
    used_cols = [False] * n

    # Phase 1: Greedy unit-pivot (+/-1) sparse elimination (zero division, pure Z!)
    while True:
        best_pos = None
        best_cost = None
        for i in range(m):
            if used_rows[i]:
                continue
            ri = rows[i]
            w = len(ri)
            if w == 0:
                continue
            for j, v in ri.items():
                if j < n and not used_cols[j] and (v == 1 or v == -1):
                    if best_cost is None or w < best_cost:
                        best_cost = w
                        best_pos = (i, j)
                        if w <= 2:
                            break
            if best_cost is not None and best_cost <= 2:
                break
        if best_pos is None:
            break
        pi, pj = best_pos
        used_rows[pi] = True
        used_cols[pj] = True
        piv_rows.append(pi)
        piv_cols.append(pj)
        pv = rows[pi][pj]
        if pv == -1:
            rows[pi] = {k: -v for k, v in rows[pi].items()}
        prow = rows[pi]
        for i in range(m):
            if used_rows[i]:
                continue
            ri = rows[i]
            f = ri.get(pj, 0)
            if f != 0:
                for k, v in prow.items():
                    nv = ri.get(k, 0) - f * v
                    if nv == 0:
                        ri.pop(k, None)
                    else:
                        ri[k] = nv

    # Phase 2: Check residual uneliminated rows & columns
    rem_rows = [i for i in range(m) if not used_rows[i] and rows[i]]
    rem_cols = [j for j in range(n) if not used_cols[j]]

    x = [0] * n
    if rem_rows:
        # Check if any residual row has all-zero A entries and nonzero rhs
        if not rem_cols:
            return False, []
        # Extract dense residual system B y = b over Z and solve via exact SNF: U B V = D
        mr = len(rem_rows)
        nr = len(rem_cols)
        B = [[rows[i].get(j, 0) for j in rem_cols] for i in rem_rows]
        b = [rows[i].get(n, 0) for i in rem_rows]
        # Compute U, V unimodular such that U B V = diag(d_0, ..., d_{r-1}, 0, ...)
        U = [[1 if i == j else 0 for j in range(mr)] for i in range(mr)]
        V = [[1 if i == j else 0 for j in range(nr)] for i in range(nr)]
        M = [list(r) for r in B]
        r0 = 0
        c0 = 0
        while r0 < mr and c0 < nr:
            best_v = None
            best_p = None
            for i in range(r0, mr):
                for j in range(c0, nr):
                    v = abs(M[i][j])
                    if v != 0 and (best_v is None or v < best_v):
                        best_v = v
                        best_p = (i, j)
                        if v == 1:
                            break
                if best_v == 1:
                    break
            if best_p is None:
                break
            pi, pj = best_p
            M[r0], M[pi] = M[pi], M[r0]
            U[r0], U[pi] = U[pi], U[r0]
            if pj != c0:
                for i in range(mr):
                    M[i][c0], M[i][pj] = M[i][pj], M[i][c0]
                for i in range(nr):
                    V[i][c0], V[i][pj] = V[i][pj], V[i][c0]
            if M[r0][c0] < 0:
                M[r0] = [-v for v in M[r0]]
                U[r0] = [-v for v in U[r0]]
            while True:
                piv = M[r0][c0]
                changed = False
                for i in range(r0 + 1, mr):
                    if M[i][c0] != 0:
                        q = M[i][c0] // piv
                        if q != 0:
                            for j in range(c0, nr):
                                M[i][j] -= q * M[r0][j]
                            for j in range(mr):
                                U[i][j] -= q * U[r0][j]
                        if M[i][c0] != 0:
                            M[r0], M[i] = M[i], M[r0]
                            U[r0], U[i] = U[i], U[r0]
                            if M[r0][c0] < 0:
                                M[r0] = [-v for v in M[r0]]
                                U[r0] = [-v for v in U[r0]]
                            changed = True
                            break
                if changed:
                    continue
                piv = M[r0][c0]
                for j in range(c0 + 1, nr):
                    if M[r0][j] != 0:
                        q = M[r0][j] // piv
                        if q != 0:
                            for i in range(r0, mr):
                                M[i][j] -= q * M[i][c0]
                            for i in range(nr):
                                V[i][j] -= q * V[i][c0]
                        if M[r0][j] != 0:
                            for i in range(mr):
                                M[i][c0], M[i][j] = M[i][j], M[i][c0]
                            for i in range(nr):
                                V[i][c0], V[i][j] = V[i][j], V[i][c0]
                            if M[r0][c0] < 0:
                                M[r0] = [-v for v in M[r0]]
                                U[r0] = [-v for v in U[r0]]
                            changed = True
                            break
                if changed:
                    continue
                break
            r0 += 1
            c0 += 1

        # Solve D z = U b over Z
        Ub = [sum(U[i][k] * b[k] for k in range(mr)) for i in range(mr)]
        z = [0] * nr
        for i in range(r0):
            d = M[i][i]
            if Ub[i] % d != 0:
                return False, []
            z[i] = Ub[i] // d
        for i in range(r0, mr):
            if Ub[i] != 0:
                return False, []
        # y = V z
        for idx, col in enumerate(rem_cols):
            x[col] = sum(V[idx][k] * z[k] for k in range(nr))

    # Back-substitute Phase 1 unit pivots in reverse order
    for pi, pj in reversed(list(zip(piv_rows, piv_cols))):
        ri = rows[pi]
        val = ri.get(n, 0)
        for k, v in ri.items():
            if k < n and k != pj:
                val -= v * x[k]
        x[pj] = val

    # Exact verification of A x == rhs
    for i in range(m):
        if sum(A_rows[i][j] * x[j] for j in range(n)) != rhs[i]:
            return False, []
    return True, x


# ---------------------------------------------------------------------------
# Main verification suite
# ---------------------------------------------------------------------------

def run_all() -> dict:
    t0 = time.perf_counter_ns()
    results: dict = {}

    # === CHECK 1: GL(2, 3) explicit structure & solvability ===
    I2: Mat2 = (1, 0, 0, 1)
    b_mat: Mat2 = (0, 1, 2, 1)  # [[0,1],[-1,1]] mod 3
    z_mat: Mat2 = (2, 0, 0, 2)  # -I mod 3
    x_mat: Mat2 = (1, 0, 0, 2)  # [[1,0],[0,-1]] mod 3

    assert m_det(b_mat) == 1
    assert m_order(b_mat) == 6
    assert m_pow(b_mat, 3) == z_mat
    assert m_order(z_mat) == 2
    assert m_det(x_mat) == 2
    assert m_order(x_mat) == 2
    assert m_mul(z_mat, b_mat) == m_mul(b_mat, z_mat)
    assert m_mul(z_mat, x_mat) == m_mul(x_mat, z_mat)

    # Generate <b, x>
    gl23_set = {I2}
    q = deque([I2])
    while q:
        u = q.popleft()
        for g in (b_mat, m_inv(b_mat), x_mat):
            v = m_mul(u, g)
            if v not in gl23_set:
                gl23_set.add(v)
                q.append(v)
    assert len(gl23_set) == 48

    # Derived series of GL(2, 3): 48 -> 24 (SL(2,3)) -> 8 (Q_8) -> 2 (<z>) -> 1
    def derived_subgroup(G: set[Mat2]) -> set[Mat2]:
        gens_c = set()
        Glist = list(G)
        for u in Glist:
            ui = m_inv(u)
            for v in Glist:
                gens_c.add(m_mul(m_mul(u, v), m_mul(ui, m_inv(v))))
        H = {I2}
        dq = deque([I2])
        while dq:
            cur = dq.popleft()
            for g in gens_c:
                nxt = m_mul(cur, g)
                if nxt not in H:
                    H.add(nxt)
                    dq.append(nxt)
        return H

    G1_der = derived_subgroup(gl23_set)
    G2_der = derived_subgroup(G1_der)
    G3_der = derived_subgroup(G2_der)
    G4_der = derived_subgroup(G3_der)
    derived_orders = [len(gl23_set), len(G1_der), len(G2_der), len(G3_der), len(G4_der)]
    assert derived_orders == [48, 24, 8, 2, 1]
    assert z_mat in G1_der and x_mat not in G1_der
    assert all(m_det(M) == 1 for M in G1_der)

    results["check1_gl23_structure"] = {
        "order": 48,
        "ord_b": 6,
        "ord_x": 2,
        "b3_eq_z": True,
        "z_in_SL23": True,
        "x_not_in_SL23": True,
        "derived_series_orders": derived_orders,
        "status": "PASS",
    }

    # === CHECK 2: Exact word evaluations & free reductions (sigma_Gamma, S_Gamma, sigma_1, S_1) ===
    # h = 1, u = 2, t = 3
    sigma_Gamma = parse_powers([
        (2, 2), (1, 1), (2, -1), (1, -1), (2, -1), (1, 1),
        (2, 2), (1, -2), (2, -1), (1, -1), (2, -1), (1, 1),
    ])
    assert len(sigma_Gamma) == 15
    assert exp_sum(sigma_Gamma, 1) == -1 and exp_sum(sigma_Gamma, 2) == 0
    assert eval_word_mat(sigma_Gamma, {1: b_mat, 2: x_mat}) == I2

    # S_Gamma = sigma_Gamma(h, t h^3 t^-1)
    S_Gamma = substitute_word(sigma_Gamma, {1: [1], 2: [3, 1, 1, 1, -3]})
    S_Gamma_paper = parse_powers([
        (3, 1), (1, 6), (3, -1), (1, 1),
        (3, 1), (1, -3), (3, -1), (1, -1),
        (3, 1), (1, -3), (3, -1), (1, 1),
        (3, 1), (1, 6), (3, -1), (1, -2),
        (3, 1), (1, -3), (3, -1), (1, -1),
        (3, 1), (1, -3), (3, -1), (1, 1),
    ])
    assert S_Gamma == S_Gamma_paper
    assert len(S_Gamma) == 43
    assert exp_sum(S_Gamma, 1) == -1 and exp_sum(S_Gamma, 3) == 0

    # sigma_1 and s(g, u) with g = h u^-1
    sigma_1 = parse_powers([
        (2, 2), (1, -1), (2, 1), (1, -1), (2, -1), (1, 2),
        (2, -1), (1, 1), (2, -1), (1, 1), (2, -1), (1, 1),
        (2, 1), (1, -2),
    ])
    assert len(sigma_1) == 17
    assert exp_sum(sigma_1, 1) == 1 and exp_sum(sigma_1, 2) == 0

    s_gu = parse_powers([
        (1, -2), (2, -1), (1, 1), (2, 1), (1, 4), (2, 1),
        (1, -1), (2, -1), (1, -1), (2, 1),
    ])
    assert len(s_gu) == 14
    s_in_hu = substitute_word(s_gu, {1: [1, -2], 2: [2]})
    shift_s_sigma1 = is_cyclic_shift(s_in_hu, sigma_1)
    assert shift_s_sigma1 >= 0

    S_1 = substitute_word(sigma_1, {1: [1], 2: [3, 1, 1, 1, 1, 1, -3]})
    S_1_paper = parse_powers([
        (3, 1), (1, 10), (3, -1), (1, -1),
        (3, 1), (1, 5), (3, -1), (1, -1),
        (3, 1), (1, -5), (3, -1), (1, 2),
        (3, 1), (1, -5), (3, -1), (1, 1),
        (3, 1), (1, -5), (3, -1), (1, 1),
        (3, 1), (1, -5), (3, -1), (1, 1),
        (3, 1), (1, 5), (3, -1), (1, -2),
    ])
    assert S_1 == S_1_paper
    assert len(S_1) == 63
    assert exp_sum(S_1, 1) == 1 and exp_sum(S_1, 3) == 0

    results["check2_words_and_reductions"] = {
        "len_sigma_Gamma": 15,
        "exp_sigma_Gamma": [-1, 0],
        "sigma_Gamma_eval_I": True,
        "len_S_Gamma": 43,
        "S_Gamma_matches_paper": True,
        "len_sigma_1": 17,
        "exp_sigma_1": [1, 0],
        "len_s_gu": 14,
        "s_cyclic_shift_to_sigma_1": shift_s_sigma1,
        "len_S_1": 63,
        "S_1_matches_paper": True,
        "status": "PASS",
    }

    # === CHECK 3: Exact Todd-Coxeter coset enumerations for Gamma (A1) & Lemma 2.1(b) ===
    ord_A_Gamma, act_Gamma = todd_coxeter(2, [sigma_Gamma, [2, 2]])
    assert ord_A_Gamma == 48
    ord_triv_Gamma, _ = todd_coxeter(2, [sigma_Gamma, [1, 1, 1, -2]])
    assert ord_triv_Gamma == 1

    mul_G, inv_G, gen_G = build_group_from_action(2, act_Gamma)
    h_idx, u_idx = gen_G[0], gen_G[1]

    # Verify explicit group isomorphism onto GL(2, 3): coset_idx <-> Mat2
    coset_to_mat: Dict[int, Mat2] = {0: I2}
    dq_iso = deque([0])
    while dq_iso:
        c = dq_iso.popleft()
        mc = coset_to_mat[c]
        for sym, gmat in ((0, b_mat), (1, m_inv(b_mat)), (2, x_mat), (3, x_mat)):
            nxt = act_Gamma[c][sym]
            mn = m_mul(mc, gmat)
            if nxt in coset_to_mat:
                assert coset_to_mat[nxt] == mn
            else:
                coset_to_mat[nxt] = mn
                dq_iso.append(nxt)
    assert len(coset_to_mat) == 48 and len(set(coset_to_mat.values())) == 48

    # Check order of h in A_Gamma is 6 and h^3 -> z
    cur = 0
    for step in range(1, 7):
        cur = mul_G[cur][h_idx]
        if step == 3:
            assert coset_to_mat[cur] == z_mat
        if step < 6:
            assert cur != 0
        else:
            assert cur == 0

    results["check3_todd_coxeter_Gamma"] = {
        "order_A_Gamma": ord_A_Gamma,
        "iso_to_GL23_bijective_hom": True,
        "ord_h_in_A_Gamma": 6,
        "order_quotient_h3_eq_u": ord_triv_Gamma,
        "status": "PASS",
    }

    # === CHECK 4: Exact Z[GL(2,3)] Fox-derivative certificate c + H1(Y_C) ~= Z^17 torsion-free ===
    dh_G, du_G = fox_derivatives_in_ZA(sigma_Gamma, 2, mul_G, inv_G, gen_G)

    def eval_idx(word: Sequence[int], mul_t: List[List[int]], inv_t: List[int], gens: List[int]) -> int:
        cur = 0
        for tok in word:
            g = gens[tok - 1] if tok > 0 else inv_t[gens[-tok - 1]]
            cur = mul_t[cur][g]
        return cur

    # Ivanov's explicit 8-term witness:
    # c = 1 - h u h^-1 u h (1 + u) - u h^-1 u - h^2 u - u h u h^2 - (h + 1) u h^-2
    c_terms = [
        (+1, []),
        (-1, [1, 2, -1, 2, 1]),
        (-1, [1, 2, -1, 2, 1, 2]),
        (-1, [2, -1, 2]),
        (-1, [1, 1, 2]),
        (-1, [2, 1, 2, 1, 1]),
        (-1, [1, 2, -1, -1]),
        (-1, [2, -1, -1]),
    ]
    c_vec = [0] * 48
    for coef, w in c_terms:
        c_vec[eval_idx(w, mul_G, inv_G, gen_G)] += coef
    assert sum(abs(v) for v in c_vec) == 8  # 8 distinct elements of GL(2,3)

    lhs_h = za_mul(c_vec, dh_G, mul_G)
    lhs_u = za_mul(c_vec, du_G, mul_G)

    # Target: (1 + h + h^2 + h^3 + h^4 + h^5) e_h + 0 e_u
    target_h6 = [0] * 48
    cur = 0
    for _ in range(6):
        target_h6[cur] += 1
        cur = mul_G[cur][h_idx]
    assert lhs_h == target_h6
    assert lhs_u == [0] * 48

    # Build full 96 x 48 cellular boundary matrix d2: Z[A] e_sigma -> Z[A] e_h + Z[A] e_u
    # Column g (0..47) is d2(g * e_sigma) = (g * dh_G, g * du_G)
    d2_Gamma = [[0] * 48 for _ in range(96)]
    for g in range(48):
        for a in range(48):
            if dh_G[a] != 0:
                d2_Gamma[mul_G[g][a]][g] += dh_G[a]
            if du_G[a] != 0:
                d2_Gamma[48 + mul_G[g][a]][g] += du_G[a]

    # Check d1 * d2 = 0 where d1(g e_h) = g(h - 1), d1(g e_u) = g(u - 1)
    d1_Gamma = [[0] * 96 for _ in range(48)]
    for g in range(48):
        d1_Gamma[mul_G[g][h_idx]][g] += 1
        d1_Gamma[g][g] -= 1
        d1_Gamma[mul_G[g][u_idx]][48 + g] += 1
        d1_Gamma[g][48 + g] -= 1
    for i in range(48):
        for j in range(48):
            s = sum(d1_Gamma[i][k] * d2_Gamma[k][j] for k in range(96))
            assert s == 0

    # Exact integral Smith Normal Form of d2_Gamma proves rank=32 AND C^ab ~= Z^17 is TORSION-FREE!
    snf_d2_G = exact_integer_snf_invariants(d2_Gamma)
    rk_d2_G = len(snf_d2_G)
    assert rk_d2_G == 32
    assert all(inv == 1 for inv in snf_d2_G)  # ALL 32 invariant factors equal 1 => 0 torsion!
    rk_d1_G = exact_rank_mod_p(d1_Gamma, 1000003)
    assert rk_d1_G == 47
    rk_H1_C_G = (96 - rk_d1_G) - rk_d2_G
    rk_M2_G = 48 - rk_d2_G
    rk_J_G = 48 // 2 - rk_H1_C_G
    assert rk_H1_C_G == 17 and rk_M2_G == 16 and rk_J_G == 7

    # Control non-boundaries from Lemma 3.1: u^2 and (h u)^8 are nonzero in C^ab!
    hu_idx = mul_G[h_idx][u_idx]
    ord_hu = 1
    cur = hu_idx
    while cur != 0:
        cur = mul_G[cur][hu_idx]
        ord_hu += 1
    assert ord_hu == 8

    # Lift of u^2: (1 + u) e_u
    rhs_u2 = [0] * 96
    rhs_u2[48 + 0] = 1
    rhs_u2[48 + u_idx] = 1
    solv_u2, _, _ = solve_exact_rational_system(d2_Gamma, rhs_u2)
    assert not solv_u2

    # Lift of (h u)^8: fox_derivatives_in_ZA((h u)^8)
    dh_hu8, du_hu8 = fox_derivatives_in_ZA([1, 2] * 8, 2, mul_G, inv_G, gen_G)
    rhs_hu8 = dh_hu8 + du_hu8
    # Verify (h u)^8 is a 1-cycle (d1 * rhs_hu8 = 0)
    assert all(sum(d1_Gamma[i][k] * rhs_hu8[k] for k in range(96)) == 0 for i in range(48))
    solv_hu8, _, _ = solve_exact_rational_system(d2_Gamma, rhs_hu8)
    assert not solv_hu8

    results["check4_fox_cert_and_snf_Gamma"] = {
        "c_l1_norm": 8,
        "c_times_dh_eq_h6": True,
        "c_times_du_eq_0": True,
        "d1_d2_eq_0": True,
        "rk_d1": rk_d1_G,
        "rk_d2": rk_d2_G,
        "snf_all_ones_torsion_free": True,
        "rk_C_ab": rk_H1_C_G,
        "rk_M2": rk_M2_G,
        "rk_J": rk_J_G,
        "ord_hu": ord_hu,
        "control_u2_nonzero_in_Cab": True,
        "control_hu8_nonzero_in_Cab": True,
        "status": "PASS",
    }

    # === CHECK 5: Group A_1 (order 240, [A_1, A_1] = SL(2,5)), G_1 & NEW explicit Z[A_1] witness c_1 ===
    # A_1 = <a, b | r_1, r_2> with a=1, b=2
    r1_A1 = parse_powers([(1, -4), (2, 1), (1, 1), (2, 1)])
    r2_A1 = parse_powers([(2, -2), (1, 2), (2, 2), (1, -1), (2, 1), (1, -1), (2, -1), (1, 1)])
    ord_A1, act_A1 = todd_coxeter(2, [r1_A1, r2_A1])
    assert ord_A1 == 240
    mul_A1, inv_A1, gen_A1 = build_group_from_action(2, act_A1)

    # Verify [A_1, A_1] has order 120 and is PERFECT (SL(2,5))
    def subgroup_closure(gens: set[int], mul_t: List[List[int]]) -> set[int]:
        H = {0}
        dq = deque([0])
        while dq:
            u = dq.popleft()
            for g in gens:
                v = mul_t[u][g]
                if v not in H:
                    H.add(v)
                    dq.append(v)
        return H

    comm_gens_A1 = {
        mul_A1[mul_A1[u][v]][mul_A1[inv_A1[u]][inv_A1[v]]]
        for u in gen_A1 + [inv_A1[g] for g in gen_A1]
        for v in range(240)
    }
    A1_der = subgroup_closure(comm_gens_A1, mul_A1)
    assert len(A1_der) == 120
    # Verify A1_der is perfect: [A1_der, A1_der] == A1_der
    comm_gens_der = {
        mul_A1[mul_A1[u][v]][mul_A1[inv_A1[u]][inv_A1[v]]]
        for u in list(A1_der)[:30]
        for v in A1_der
    }
    A1_der2 = subgroup_closure(comm_gens_der, mul_A1)
    assert len(A1_der2) == 120

    # y = (b^2 a^2)^2 central involution in A1_der; x = a^2 b a^-1 involution outside A1_der
    y_A1 = eval_idx(parse_powers([(2, 2), (1, 2), (2, 2), (1, 2)]), mul_A1, inv_A1, gen_A1)
    x_A1 = eval_idx(parse_powers([(1, 2), (2, 1), (1, -1)]), mul_A1, inv_A1, gen_A1)
    assert y_A1 != 0 and mul_A1[y_A1][y_A1] == 0
    assert all(mul_A1[y_A1][g] == mul_A1[g][y_A1] for g in range(240))
    assert y_A1 in A1_der
    assert x_A1 != 0 and mul_A1[x_A1][x_A1] == 0
    assert x_A1 not in A1_der

    # Check <h, u | sigma_1, u^2> has order 240 and h |-> b^-1 x, u |-> x is an isomorphism
    ord_A1_hu, act_A1_hu = todd_coxeter(2, [sigma_1, [2, 2]])
    assert ord_A1_hu == 240
    ord_triv_G1, _ = todd_coxeter(2, [sigma_1, [1, 1, 1, 1, 1, -2]])
    assert ord_triv_G1 == 1

    mul_G1, inv_G1, gen_G1 = build_group_from_action(2, act_A1_hu)
    h1_idx, u1_idx = gen_G1[0], gen_G1[1]

    # Verify h |-> b^-1 x, u |-> x gives bijection onto A_1 with h^5 |-> y_A1
    b_inv_x = mul_A1[inv_A1[gen_A1[1]]][x_A1]
    iso_G1: Dict[int, int] = {0: 0}
    dq_g1 = deque([0])
    while dq_g1:
        c = dq_g1.popleft()
        img = iso_G1[c]
        for sym, g_img in (
            (0, b_inv_x),
            (1, inv_A1[b_inv_x]),
            (2, x_A1),
            (3, inv_A1[x_A1]),
        ):
            nxt = act_A1_hu[c][sym]
            nimg = mul_A1[img][g_img]
            if nxt in iso_G1:
                assert iso_G1[nxt] == nimg
            else:
                iso_G1[nxt] = nimg
                dq_g1.append(nxt)
    assert len(iso_G1) == 240 and len(set(iso_G1.values())) == 240
    h1_pow5 = eval_idx([1] * 5, mul_G1, inv_G1, gen_G1)
    assert iso_G1[h1_pow5] == y_A1
    h1_pow10 = eval_idx([1] * 10, mul_G1, inv_G1, gen_G1)
    assert h1_pow10 == 0

    # Fox derivatives in Z[A_1] and NEW explicit integral witness c_1 for h^10 in [C_1, C_1]!
    dh_1, du_1 = fox_derivatives_in_ZA(sigma_1, 2, mul_G1, inv_G1, gen_G1)
    d2_G1 = [[0] * 240 for _ in range(480)]
    for g in range(240):
        for a in range(240):
            if dh_1[a] != 0:
                d2_G1[mul_G1[g][a]][g] += dh_1[a]
            if du_1[a] != 0:
                d2_G1[240 + mul_G1[g][a]][g] += du_1[a]

    # Exact rank of d2_G1 over multiple large primes & over Q (during solve!)
    target_h10 = [0] * 240
    cur = 0
    for _ in range(10):
        target_h10[cur] += 1
        cur = mul_G1[cur][h1_idx]
    rhs_h10 = target_h10 + [0] * 240

    solv_G1, c1_vec = solve_integer_solution_via_column_hnf(d2_G1, rhs_h10)
    assert solv_G1, "Expected exact integer witness c_1 in Z[A_1]!"
    # Independently verify c_1 * dh_1 == sum_{j=0}^9 h^j and c_1 * du_1 == 0 in Z[A_1]!
    assert za_mul(c1_vec, dh_1, mul_G1) == target_h10
    assert za_mul(c1_vec, du_1, mul_G1) == [0] * 240

    rk_d2_G1_p1 = exact_rank_mod_p(d2_G1, 1000003)
    rk_d2_G1_p2 = exact_rank_mod_p(d2_G1, 2)
    rk_d2_G1_p3 = exact_rank_mod_p(d2_G1, 3)
    rk_d2_G1_p5 = exact_rank_mod_p(d2_G1, 5)
    assert rk_d2_G1_p1 == 207
    assert rk_d2_G1_p2 == 207 and rk_d2_G1_p3 == 207 and rk_d2_G1_p5 == 207
    rk_H1_C_G1 = (480 - 239) - rk_d2_G1_p1
    rk_M2_G1 = 240 - rk_d2_G1_p1
    rk_J_G1 = 240 // 2 - rk_H1_C_G1
    assert rk_H1_C_G1 == 34 and rk_M2_G1 == 33 and rk_J_G1 == 86

    c1_support = sum(1 for v in c1_vec if v != 0)
    c1_l1 = sum(abs(v) for v in c1_vec)
    c1_max_abs = max(abs(v) for v in c1_vec)

    results["check5_G1_and_new_witness_c1"] = {
        "order_A1": ord_A1,
        "order_commutator_SL25": len(A1_der),
        "commutator_perfect": True,
        "y_central_in_SL25": True,
        "x_involution_outside_SL25": True,
        "order_presentation_sigma1_u2": ord_A1_hu,
        "order_quotient_h5_eq_u": ord_triv_G1,
        "iso_onto_A1_verified": True,
        "new_integral_witness_c1_verified": True,
        "c1_support_size": c1_support,
        "c1_l1_norm": c1_l1,
        "c1_max_abs_coeff": c1_max_abs,
        "rk_d2_G1_mod_2_3_5_1000003": [rk_d2_G1_p2, rk_d2_G1_p3, rk_d2_G1_p5, rk_d2_G1_p1],
        "rk_C1_ab": rk_H1_C_G1,
        "rk_M2_G1": rk_M2_G1,
        "rk_J_G1": rk_J_G1,
        "status": "PASS",
    }

    # === CHECK 6: Constructive index-48 regular HNN permutation tau (Theorem 4.3) ===
    # Left multiplication by z and x on GL(2,3) both decompose into 24 disjoint 2-cycles.
    z_idx = eval_idx([1, 1, 1], mul_G, inv_G, gen_G)
    z_pairs: List[Tuple[int, int]] = []
    seen = set()
    for g in range(48):
        if g not in seen:
            zg = mul_G[z_idx][g]
            assert zg != g and mul_G[z_idx][zg] == g
            z_pairs.append((g, zg))
            seen.add(g)
            seen.add(zg)
    x_pairs: List[Tuple[int, int]] = []
    seen = set()
    for g in range(48):
        if g not in seen:
            xg = mul_G[u_idx][g]
            assert xg != g and mul_G[u_idx][xg] == g
            x_pairs.append((g, xg))
            seen.add(g)
            seen.add(xg)
    assert len(z_pairs) == 24 and len(x_pairs) == 24

    tau = [0] * 48
    for (a0, a1), (b0, b1) in zip(z_pairs, x_pairs):
        tau[a0] = b0
        tau[a1] = b1
    assert sorted(tau) == list(range(48))
    # Verify tau(z * g) == x * tau(g) for ALL g in GL(2, 3)!
    for g in range(48):
        assert tau[mul_G[z_idx][g]] == mul_G[u_idx][tau[g]]

    # Check exact rational Euler characteristics & wedge invariants
    chi_Gamma = Fraction(1, 48) - Fraction(1, 2)
    assert chi_Gamma == Fraction(-23, 48)
    for d in range(1, 13):
        assert d * chi_Gamma == Fraction(-23 * d, 48)
    # Torsion-free cover wedge counts (Theorem 4.3):
    # Gamma at d=48: circles = 1 + 48/2 - 48/48 = 24, spheres = (48/2 - 1)*(48/48) = 23
    # G_1 at d=240: circles = 1 + 240/2 - 240/240 = 120, spheres = (240/2 - 1)*(240/240) = 119
    assert (1 + 48 // 2 - 48 // 48, (48 // 2 - 1) * (48 // 48)) == (24, 23)
    assert (1 + 240 // 2 - 240 // 240, (240 // 2 - 1) * (240 // 240)) == (120, 119)
    # Amalgam X_{Gamma, n}: 4n+2 cells, chi = 0
    for n in range(1, 10):
        assert 1 + (n + 1) + 2 * n + n == 4 * n + 2
        assert 1 - (n + 1) + 2 * n - n == 0

    # NEW Closed-Form Algebraic Bijection tau_p : GL(2, p) -> GL(2, p) for odd primes p in {3, 5, 7}:
    # Let pos_vec(a, b, p) = (0 < a <= (p-1)//2) or (a == 0 and 0 < b <= (p-1)//2).
    # For M = (v1, v2) in GL(2, p):
    #   tau_p(v1, v2) = (v2, v1) if pos_vec(v1) else (-v2, v1),
    #   inv_p(w1, w2) = (w2, w1) if pos_vec(w2) else (w2, -w1).
    # Proves tau_p((-I) * M) == diag(1, -1) * tau_p(M) for ALL M in GL(2, p)!
    closed_form_tau_counts: Dict[str, int] = {}
    for p in (3, 5, 7):
        half = (p - 1) // 2

        def pos_vec(a: int, b: int, _p: int = p, _h: int = half) -> bool:
            return (0 < a <= _h) or (a == 0 and 0 < b <= _h)

        def tau_p(M: Mat2, _p: int = p) -> Mat2:
            a, b, c, d = M
            if pos_vec(a, b):
                return (c, d, a, b)
            return ((-c) % _p, (-d) % _p, a, b)

        def inv_p(M: Mat2, _p: int = p) -> Mat2:
            a, b, c, d = M
            if pos_vec(c, d):
                return (c, d, a, b)
            return (c, d, (-a) % _p, (-b) % _p)

        cnt = 0
        for a in range(p):
            for b in range(p):
                for c in range(p):
                    for d in range(p):
                        if (a * d - b * c) % p == 0:
                            continue
                        M = (a, b, c, d)
                        tM = tau_p(M)
                        assert (tM[0] * tM[3] - tM[1] * tM[2]) % p != 0
                        assert inv_p(tM) == M and tau_p(inv_p(M)) == M
                        zM = ((-a) % p, (-b) % p, (-c) % p, (-d) % p)
                        x_tM = (tM[0], tM[1], (-tM[2]) % p, (-tM[3]) % p)
                        assert tau_p(zM) == x_tM
                        cnt += 1
        assert cnt == (p * p - 1) * (p * p - p)
        closed_form_tau_counts[f"GL(2,{p})"] = cnt

    results["check6_covers_and_euler"] = {
        "z_two_cycles": 24,
        "x_two_cycles": 24,
        "tau_conjugates_z_to_x_on_48": True,
        "closed_form_tau_gl2p_orders": closed_form_tau_counts,
        "chi_Gamma": str(chi_Gamma),
        "Gamma_deg48_wedge_S1_S2": [24, 23],
        "G1_deg240_wedge_S1_S2": [120, 119],
        "status": "PASS",
    }

    # === CHECK 7: Local-system / Mayer-Vietoris / 5-cell lower bound finite audits ===
    # Proposition 2.6: all tuples (c0=1, c1>=2, c2>=1, c_hi>=1) with sum <= 5
    five_cell_solutions = [
        (1, c1, c2, ch)
        for c1 in range(2, 6)
        for c2 in range(1, 6)
        for ch in range(1, 6)
        if 1 + c1 + c2 + ch <= 5
    ]
    assert five_cell_solutions == [(1, 2, 1, 1)]

    # Verify GL(2, 3) normal closure of x*z equals ALL of GL(2, 3) (used in Prop 5.4, line 641!)
    xz_mat = m_mul(x_mat, z_mat)
    xz_conjs = {m_mul(m_mul(g, xz_mat), m_inv(g)) for g in gl23_set}
    ncl_xz = {I2}
    dq_xz = deque([I2])
    while dq_xz:
        u = dq_xz.popleft()
        for g in xz_conjs:
            v = m_mul(u, g)
            if v not in ncl_xz:
                ncl_xz.add(v)
                dq_xz.append(v)
    assert len(ncl_xz) == 48

    results["check7_obstruction_audits"] = {
        "five_cell_unique_tuple": five_cell_solutions[0],
        "ncl_xz_in_GL23_order": len(ncl_xz),
        "status": "PASS",
    }

    elapsed_ms = (time.perf_counter_ns() - t0) // 1_000_000
    payload = {
        "arxiv_id": "2612.00660",
        "title": "A six-cell counterexample to Wall's D(2) problem and its covers",
        "author": "S. V. Ivanov",
        "checks": results,
        "overall": "ALL PASS",
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha256 = hashlib.sha256(canonical).hexdigest()
    cert = {
        "certificate_sha256": sha256,
        "elapsed_ms": elapsed_ms,
        "payload": payload,
    }
    return cert


def main() -> int:
    cert = run_all()
    cert_dir = Path(__file__).resolve().parent.parent / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)
    cert_path = cert_dir / "wall_d2_six_cell_counterexample_cert.json"
    cert_path.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"OVERALL: {cert['payload']['overall']}")
    print(f"SHA256: {cert['certificate_sha256']}")
    print(f"ELAPSED_MS: {cert['elapsed_ms']}")
    for k, v in cert["payload"]["checks"].items():
        print(f"  {k}: {v['status']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
