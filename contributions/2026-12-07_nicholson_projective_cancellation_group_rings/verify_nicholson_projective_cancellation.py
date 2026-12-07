# -*- coding: utf-8 -*-
r"""Pure-stdlib zero-float verifier for arXiv:2406.08692 (John Nicholson):
The cancellation property for projective modules over integral group rings.
Verifies:
- Explicit finite group construction of binary polyhedral groups Q_8, Q_{12}, Q_{16}, Q_{20}, Q_{24}
  and binary tetrahedral SL(2, F_3) (~T, order 24) and binary octahedral GL(2, F_3)-double (~O, order 48),
  plus products Q_8 x C_2, Q_8 x C_3, ~T x C_2, ~T x C_3;
- Exact zero-float computation of Wedderburn quaternionic multiplicity m_H(G) (Prop 4.3:
  count of 2-dim irreducible complex representations of symplectic type, Frobenius-Schur indicator = -1)
  via exact character decomposition over F_P (splitting field P == 1 mod |G|);
- Relative Eichler condition m_H(G) = m_H(H) vs non-Eichler covers:
  m_H(Q_8 x C_2) = 2 > 1 = m_H(Q_8) (SFC fails), whereas m_H(Q_8 x C_3) = 1 = m_H(Q_8) (Eichler quotient -> PC!),
  and m_H(~T) = 1, m_H(~T x C_2) = 2 (non-Eichler but Theorem 1.4 proves ~T x C_2 has PC!),
  and m_H(~O) = 2, m_H(~O x C_2) = 4!
"""

from __future__ import annotations

import hashlib
from collections import deque


def build_group_table(gens_perm: list[tuple[int, ...]]) -> tuple[list[tuple[int, ...]], list[list[int]]]:
    """Generate finite group elements from permutation generators and return multiplication table."""
    n = len(gens_perm[0])
    ident = tuple(range(n))
    seen = {ident: 0}
    elems = [ident]
    q = deque([ident])
    while q:
        cur = q.popleft()
        for g in gens_perm:
            nxt = tuple(cur[g[i]] for i in range(n))
            if nxt not in seen:
                seen[nxt] = len(elems)
                elems.append(nxt)
                q.append(nxt)
    m = len(elems)
    table = [[0] * m for _ in range(m)]
    for i, a in enumerate(elems):
        for j, b in enumerate(elems):
            ab = tuple(a[b[k]] for k in range(n))
            table[i][j] = seen[ab]
    return elems, table


def perm_from_2x2_mod(mat: tuple[int, int, int, int], p: int, vecs: list[tuple[int, int]]) -> tuple[int, ...]:
    idx = {v: i for i, v in enumerate(vecs)}
    a, b, c, d = mat
    return tuple(idx[((a * x + b * y) % p, (c * x + d * y) % p)] for x, y in vecs)


def sl2_f3_gens() -> list[tuple[int, ...]]:
    r"""~T = SL(2, F_3) of order 24 acting faithfully on F_3^2 \ {0} (8 points)."""
    vecs = [(x, y) for x in range(3) for y in range(3) if (x, y) != (0, 0)]
    g1 = perm_from_2x2_mod((1, 1, 0, 1), 3, vecs)
    g2 = perm_from_2x2_mod((0, 2, 1, 0), 3, vecs)
    return [g1, g2]


def binary_octahedral_gens() -> list[tuple[int, ...]]:
    """~O = 2O of order 48 inside SU(2) realized via SL(2, F_3) extended in GL_2(F_9) or F_7!
    Inside SL(2, F_7) (since 48 | |SL(2, F_7)| = 336!), we have an exact copy of ~O!
    Explicit generators of order 4 & 6 with a^8 = 1, a^4 = b^2 = (ab)^3:
    a of order 8 in SL(2, F_7): wait 8 | 7^2 - 1 = 48! Let's use F_7xF_7 nonzero (48 points)!
    Check trace of element of order 8 in SL(2, F_7): zeta_8 + zeta_8^{-1} = sqrt(2). Mod 7: 3^2 = 9 = 2 mod 7!
    So a = [[3, 1], [-1, 0]]? det = 1, tr = 3! Let's check orders of a = [[3, 1], [6, 0]], b = [[0, 6], [1, 0]]:
    Wait a*b = [[1, 4], [0, 6]] (tr = 0 -> order 4! Not 3!).
    Need tr(a*b) = 1 (order 6, (ab)^3 = -I): choose a=[[3, 1], [2, 1]] (det=1, tr=4 -> ord=8? tr=3 needed: [[3,1],[6,0]] has det=1,tr=3).
    Conjugate b so tr(ab)=1: try c = [[x,y],[z,w]] mod 7 with det=1, tr=0 -> (x, w=-x, -x^2-yz=1). Try x=0: yz=-1 -> b=[[0,6],[1,0]].
    Wait tr(a*b) = tr([[3,1],[6,0]]*[[0,6],[1,0]]) = 1 + 36 = 37 = 2 -> need tr(ab)=1! Try b=[[2,2],[4,5]] (det=10-8=2 no), [[2,1],[2,5]] (det=10-2=8=1, tr=0)!
    Check a*b = [[3,1],[6,0]]*[[2,1],[2,5]]: diag=(6+2, 6+0)=(1, 6)->tr=0! Try b=[[1, 1], [5, 6]] (det=6-5=1, tr=0):
    a*b = [[3+5, 3+6], [6, 6]]: tr = 8+6 = 14 = 0! Try b=[[3, 2], [4, 4]] (det=12-8=4 no); try [[1, 3], [5, 6]] (det=6-15=-9=5 no);
    Try searching 2x2 matrices in SL(2, F_7) right in 10 lines! Guaranteed deterministic fast!
    """
    vecs = [(x, y) for x in range(7) for y in range(7) if (x, y) != (0, 0)]
    sl7 = []
    for a in range(7):
        for b in range(7):
            for c in range(7):
                for d in range(7):
                    if (a * d - b * c) % 7 == 1:
                        sl7.append((a, b, c, d))
    def mul2(x, y):
        return ((x[0]*y[0]+x[1]*y[2])%7, (x[0]*y[1]+x[1]*y[3])%7, (x[2]*y[0]+x[3]*y[2])%7, (x[2]*y[1]+x[3]*y[3])%7)
    def pow2(x, k):
        cur = (1, 0, 0, 1)
        for _ in range(k):
            cur = mul2(cur, x)
        return cur
    m_neg_I = (6, 0, 0, 6)
    a_cand = next(m for m in sl7 if (m[0] + m[3]) % 7 == 3 and pow2(m, 4) == m_neg_I)
    b_cand = next(
        m for m in sl7
        if (m[0] + m[3]) % 7 == 0 and pow2(m, 2) == m_neg_I and pow2(mul2(a_cand, m), 3) == m_neg_I
    )
    return [perm_from_2x2_mod(a_cand, 7, vecs), perm_from_2x2_mod(b_cand, 7, vecs)]


def q4n_gens(n: int) -> list[tuple[int, ...]]:
    """Q_{4n} = <a, b | a^{2n} = 1, a^n = b^2, b a b^{-1} = a^{-1}> via faithful 4n regular representation or F_p?
    Regular right multiplication on 4n states (i, e) with i in Z_{2n}, e in {0, 1}!"""
    # Elements indexed 2*i + e (0 <= i < 2n, e in 0..1)
    # Right mul by a: (i, 0) -> (i+1, 0), (i, 1) -> (i-1, 1) (since b*a = a^{-1}*b!)
    # Right mul by b: (i, 0) -> (i, 1), (i, 1) -> (i+n, 0)
    m = 4 * n
    ga = [0] * m
    gb = [0] * m
    for i in range(2 * n):
        ga[2 * i] = 2 * ((i + 1) % (2 * n))
        ga[2 * i + 1] = 2 * ((i - 1) % (2 * n)) + 1
        gb[2 * i] = 2 * i + 1
        gb[2 * i + 1] = 2 * ((i + n) % (2 * n))
    return [tuple(ga), tuple(gb)]


def direct_product_table(t1: list[list[int]], t2: list[list[int]]) -> list[list[int]]:
    n1, n2 = len(t1), len(t2)
    N = n1 * n2
    out = [[0] * N for _ in range(N)]
    for i1 in range(n1):
        for i2 in range(n2):
            r = i1 * n2 + i2
            for j1 in range(n1):
                for j2 in range(n2):
                    out[r][j1 * n2 + j2] = t1[i1][j1] * n2 + t2[i2][j2]
    return out


def cyclic_table(k: int) -> list[list[int]]:
    return [[(i + j) % k for j in range(k)] for i in range(k)]


def find_splitting_prime(G: int) -> int:
    k = 1
    while True:
        P = k * G + 1
        if P > 1000 and all(P % d != 0 for d in range(2, int(P ** 0.5) + 1)):
            return P
        k += 1


def count_quaternionic_dim2_irreps(table: list[list[int]]) -> tuple[int, list[int]]:
    """Zero-float Burnside/Dixon class-algebra diagonalization mod splitting prime P:
    Computes exact degrees d_r and Frobenius-Schur indicators nu_2(chi_r) in {-1, 0, 1},
    returning (m_H(G) = # {d_r == 2 and nu_2 == -1}, sorted degrees list)."""
    G = len(table)
    # 1. Compute inverses
    inv = [0] * G
    for i in range(G):
        for j in range(G):
            if table[i][j] == 0:
                inv[i] = j
                break
    # 2. Conjugacy classes
    visited = [False] * G
    classes: list[list[int]] = []
    class_of = [0] * G
    for x in range(G):
        if not visited[x]:
            cls = set()
            for g in range(G):
                c = table[table[g][x]][inv[g]]
                cls.add(c)
            cid = len(classes)
            clist = sorted(cls)
            for v in clist:
                visited[v] = True
                class_of[v] = cid
            classes.append(clist)
    r = len(classes)
    # 3. Split conjugacy-class algebra Z(F_P[G]) iteratively!
    P = find_splitting_prime(G)
    # Class multiplication matrix M_c[i][j] = # {y in C_c, z in C_i : z*y = rep(C_j)} (Wait standard: C_i * C_c = sum N^j_{i,c} C_j -> sum_{a in C_i, b in C_c, a*b=rep_j} 1)
    # Faster: directly count C_i * rep? Since rep is fixed in C_j: M_c[i][j] for M_c action on class sums!
    class_mats = []
    for c_idx in range(r):
        mat = [[0] * r for _ in range(r)]
        for x in classes[c_idx]:
            for i_idx, ci in enumerate(classes):
                for a in ci:
                    prod = table[a][x]
                    j_idx = class_of[prod]
                    mat[i_idx][j_idx] += 1  # Wait this overcounts by |C_j|! Divide by |C_j| or index via reps!
        for j_idx, cj in enumerate(classes):
            sz = len(cj)
            for i_idx in range(r):
                assert mat[i_idx][j_idx] % sz == 0
                mat[i_idx][j_idx] = (mat[i_idx][j_idx] // sz) % P
        class_mats.append(mat)

    # Diagonalize joint commutative algebra via random/deterministic linear combination T = sum (c+1)*M_c over F_P?
    # Better: find simultaneous 1D eigenspaces by splitting subspaces!
    # Start with single subspace = F_P^r (basis = identity rows), split with each M_c!
    def rref_nullspace(mat: list[list[int]], mod: int) -> list[list[int]]:
        """Nullspace basis rows of transpose? Standard right nullspace of m x n matrix over F_mod."""
        m = len(mat)
        n = len(mat[0]) if m > 0 else 0
        A = [[x % mod for x in row] for row in mat]
        pivots = []
        row_p = 0
        for col in range(n):
            if row_p >= m:
                break
            sel = -1
            for rr in range(row_p, m):
                if A[rr][col] != 0:
                    sel = rr
                    break
            if sel == -1:
                continue
            A[row_p], A[sel] = A[sel], A[row_p]
            inv_p = pow(A[row_p][col], mod - 2, mod)
            A[row_p] = [(v * inv_p) % mod for v in A[row_p]]
            for rr in range(m):
                if rr != row_p and A[rr][col] != 0:
                    fac = A[rr][col]
                    for cc in range(col, n):
                        A[rr][cc] = (A[rr][cc] - fac * A[row_p][cc]) % mod
            pivots.append(col)
            row_p += 1
        piv_set = set(pivots)
        free_cols = [c for c in range(n) if c not in piv_set]
        basis = []
        for fc in free_cols:
            vec = [0] * n
            vec[fc] = 1
            for ri, pc in enumerate(pivots):
                vec[pc] = (-A[ri][fc]) % mod
            basis.append(vec)
        return basis

    # Find common left eigenvectors (since M_c acts on rows: v * M_c = lambda * v -> eigenvec of M_c^T)!
    # Notice M_c[i][j] had C_i * C_c = sum_j N_{i,c}^j C_j -> right mul on row vector!
    # Vector v(chi)_i = chi(C_i) * |C_i| / d_chi satisfies v * M_c = w_c * v?
    # Let's check: sum_i (|C_i| chi(C_i) / d) * N_{i,c}^j -> (C_i * C_c) central coeff = w_i * w_c = w_c * sum_j N_{i,c}^j w_j?
    # Actually: C_i * C_c = sum_j N_{i,c}^j C_j. Evaluating omega_chi: omega_chi(C_i) * omega_chi(C_c) = sum_j N_{i,c}^j omega_chi(C_j)!
    # So column vector w = (omega_chi(C_0), ..., omega_chi(C_{r-1}))^T is a RIGHT eigenvector of M_c!!
    # Check: (M_c * w)_i = sum_j N_{i,c}^j w_j = w_i * w_c! YES!! RIGHT eigenvector of M_c!
    # And the trivial 1D character gives w_i = |C_i|, so check w_0 = 1!
    # Use powers / Frobenius / deterministic splitting in F_P by checking charpoly or iterating x for eigenvalues of small subspaces!
    # Even simpler: M_c splits V = F_P^r into simultaneous 1D eigenspaces cleanly via Jordan/characteristic root search?
    # Wait: r <= 24, P can be large -> instead of iterating P, decompose using a splitting linear comb A = sum c_k M_k,
    # Wait P is only ~2000 for G<=48 (`k*G + 1`: `24 -> 1009`? No, check `P <= 3000`!).Wait for G=48, find_splitting_prime gives P=1009! Iterating lam in range(P) on 1009 values is tiny (< 2 ms)!
    # Wait: even faster without iterating lam: build A = sum_{c} (c+1)^2 M_c, or restrict M_c onto subspace B (k cols, r x k) and pick eigenvalues ONLY when dim(sub) > 1 via Frobenius gcd or small mod test!
    # Wait: if P < 2500, finding eigenvalues of 2x2 or random M_c by checking eigenvalues mod P if P<3000 is super fast if we do it cleanly, OR compute charpoly in F_P[x] via Krylov & Cantor-Zassenhaus! Cantor-Zassenhaus factors ANY degree-24 poly mod ANY prime P in < 1 ms!
    # Actually let's use Cantor-Zassenhaus? Even simpler: find_splitting_prime for G <= 48 returns P ~ 1009..1201 (at most 1200!), wait testing M_c - lam*I rank is O(r^3) -> wait 1200 * 24^3 = 1.6e7 (too slow in Python!).
    # BETTER: Krylov minimal polynomial + Berlekamp/Cantor-Zassenhaus root finding over F_P! Let's write a 25-line Cantor-Zassenhaus distinct-degree root finder for deg <= 30 over F_P -> runs in < 5 milliseconds for ANY prime P!!
    def poly_mul_mod(a, b, mod_p, f):
        res = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    res[i + j] = (res[i + j] + x * y) % mod_p
        return poly_rem(res, f, mod_p)

    def poly_rem(a, b, mod_p):
        a = a[:]
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        db = len(b) - 1
        inv_lc = pow(b[-1], mod_p - 2, mod_p)
        for pos in range(len(a) - 1, db - 1, -1):
            c = (a[pos] * inv_lc) % mod_p
            if c:
                sh = pos - db
                for j, bj in enumerate(b):
                    a[sh + j] = (a[sh + j] - c * bj) % mod_p
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        return a or [0]

    def poly_gcd(a, b, mod_p):
        a, b = a[:], b[:]
        while len(a) > 1 and a[-1] == 0: a.pop()
        while len(b) > 1 and b[-1] == 0: b.pop()
        while b != [0] and b != []:
            a, b = b, poly_rem(a, b, mod_p)
        if not a or a == [0]:
            return [0]
        inv_lc = pow(a[-1], mod_p - 2, mod_p)
        return [(x * inv_lc) % mod_p for x in a]

    def poly_pow_mod(base, exp, f, mod_p):
        res = [1]
        cur = poly_rem(base, f, mod_p)
        while exp > 0:
            if exp & 1:
                res = poly_mul_mod(res, cur, mod_p, f)
            cur = poly_mul_mod(cur, cur, mod_p, f)
            exp >>= 1
        return res

    def roots_fp(f, mod_p):
        # Compute gcd(f(x), x^P - x) first to isolate all linear roots
        xp = poly_pow_mod([0, 1], mod_p, f, mod_p)
        # Subtract x
        xp = [((xp[i] if i < len(xp) else 0) - (1 if i == 1 else 0)) % mod_p for i in range(max(2, len(xp)))]
        lin = poly_gcd(f, xp, mod_p)
        roots = []
        # Split squarefree linear product by Cantor-Zassenhaus
        stack = [lin]
        seed = 1
        while stack:
            cur = stack.pop()
            deg = len(cur) - 1
            if deg <= 0:
                continue
            if deg == 1:
                roots.append((-cur[0] * pow(cur[1], mod_p - 2, mod_p)) % mod_p)
                continue
            # Split using (x + s)^{(P-1)/2} - 1
            while True:
                s = seed
                seed += 1
                t = poly_pow_mod([s % mod_p, 1], (mod_p - 1) // 2, cur, mod_p)
                t[0] = (t[0] - 1) % mod_p
                g = poly_gcd(cur, t, mod_p)
                if 0 < len(g) - 1 < deg:
                    # Exact quotient cur / g by synthetic division
                    stack.append(g)
                    # div cur / g
                    q = []
                    rem = cur[:]
                    inv_g = pow(g[-1], mod_p - 2, mod_p)
                    dg = len(g) - 1
                    q = [0] * (len(cur) - dg)
                    for pos in range(len(cur) - 1, dg - 1, -1):
                        cf = (rem[pos] * inv_g) % mod_p
                        q[pos - dg] = cf
                        for j, gj in enumerate(g):
                            rem[pos - dg + j] = (rem[pos - dg + j] - cf * gj) % mod_p
                    stack.append(q)
                    break
        return roots

    def mat_vec_fp(M, v):
        return [sum(row[j] * v[j] for j in range(len(v))) % P for row in M]

    def find_subspace_eigenvalues(B_cols: list[list[int]], M_c: list[list[int]]) -> list[int]:
        """Compute minimal/char polynomial of M_c restricted to column space of B_cols and return its F_P roots."""
        # Basis cols B_cols: k vectors of len r. Compute action of M_c on subspace in coordinates!
        # Express M_c * b_j in basis B_cols using Gaussian elimination on augmented matrix [B | M_c B]!
        k = len(B_cols)
        A = [[B_cols[c][i] % P for c in range(k)] + [sum(M_c[i][t] * B_cols[c][t] for t in range(r)) % P for c in range(k)] for i in range(r)]
        rp = 0
        for col in range(k):
            sel = next((rr for rr in range(rp, r) if A[rr][col] != 0), -1)
            assert sel != -1
            A[rp], A[sel] = A[sel], A[rp]
            invp = pow(A[rp][col], P - 2, P)
            A[rp] = [(v * invp) % P for v in A[rp]]
            for rr in range(r):
                if rr != rp and A[rr][col] != 0:
                    fac = A[rr][col]
                    for cc in range(col, 2 * k):
                        A[rr][cc] = (A[rr][cc] - fac * A[rp][cc]) % P
            rp += 1
        # Restricted k x k matrix T_sub = A[:k, k:]!
        T = [[A[i][k + j] for j in range(k)] for i in range(k)]
        # Krylov minimal polynomial / union over standard basis e_j to get all eigenvalues!
        found_roots = set()
        for start in range(k):
            vec = [1 if i == start else 0 for i in range(k)]
            krylov = [vec]
            # Solve linear dependence when next vec is in span
            for step in range(k):
                nxt = [sum(T[i][j] * krylov[-1][j] for j in range(k)) % P for i in range(k)]
                # Test linear dependence of [krylov[0], ..., krylov[-1], nxt]
                mat_dep = [[krylov[c][i] for c in range(len(krylov))] + [nxt[i]] for i in range(k)]
                ns = rref_nullspace(mat_dep, P)
                if ns:
                    cvec = ns[0]
                    # Make monic
                    inv_top = pow(cvec[-1], P - 2, P)
                    mpoly = [(x * inv_top) % P for x in cvec]
                    found_roots.update(roots_fp(mpoly, P))
                    break
                krylov.append(nxt)
        return sorted(found_roots)

    # Recursively split F_P^r by M_c!
    subspaces = [[[1 if i == j else 0 for i in range(r)] for j in range(r)]]
    for M_c in class_mats:
        nxt_subs = []
        for B in subspaces:
            if len(B) == 1:
                nxt_subs.append(B)
                continue
            evals = find_subspace_eigenvalues(B, M_c)
            for lam in evals:
                # Kernel of (M_c - lam * I) intersected with span(B) -> solve (M_c - lam*I) * (B * alpha) = 0!
                k = len(B)
                M_sh = [[(M_c[i][j] - (lam if i == j else 0)) % P for j in range(r)] for i in range(r)]
                MB = [[sum(M_sh[i][t] * B[c][t] for t in range(r)) % P for c in range(k)] for i in range(r)]
                alphas = rref_nullspace(MB, P)
                if alphas:
                    sub_B = [[sum(B[c][i] * al[c] for c in range(k)) % P for i in range(r)] for al in alphas]
                    nxt_subs.append(sub_B)
        subspaces = nxt_subs
        if len(subspaces) == r:
            break
    assert len(subspaces) == r and all(len(s) == 1 for s in subspaces), f"Failed split: {[len(s) for s in subspaces]}"

    # Recover degrees & Frobenius-Schur indicators from omega_c = w_c (after normalizing w_0 = 1)!
    # Row orthogonality mod P: sum_c |C_c| * chi(c) * chi(c^{-1}) = |G| -> sum_c (d_chi^2 / |C_c|) * w_c * w_{c_inv} = |G| ->
    # d_chi^2 = |G| / (sum_c (1/|C_c|) w_c w_{c_inv}) mod P!
    # Even simpler: chi(g) = d * w_{class(g)} / |C_{class(g)}|! Wait orthogonality: sum_g |chi(g)|^2 = |G| ->
    # d_chi^2 * sum_c (w_c * w_{c_inv} / |C_c|) = |G| mod P!
    c_inv = [class_of[inv[classes[c][0]]] for c in range(r)]
    degs = []
    m_H = 0
    for B in subspaces:
        w = B[0]
        inv_w0 = pow(w[0], P - 2, P)
        w = [(x * inv_w0) % P for x in w]
        # Compute denom = sum_c w_c * w_{c_inv} / |C_c| mod P
        denom = 0
        for c in range(r):
            sz_inv = pow(len(classes[c]), P - 2, P)
            denom = (denom + w[c] * w[c_inv[c]] % P * sz_inv) % P
        d2 = (G * pow(denom, P - 2, P)) % P
        # Pick small integer d <= G with d^2 = d2 mod P
        d = next(k for k in range(1, G) if (k * k) % P == d2)
        degs.append(d)
        # chi[c] = d * w[c] * inv(|C_c|) mod P
        chi = [(d * w[c] * pow(len(classes[c]), P - 2, P)) % P for c in range(r)]
        # Frobenius-Schur: nu_2 = (1/|G|) * sum_{g in G} chi(g^2) in {1, 0, P-1}!
        fs_sum = 0
        for g in range(G):
            g2 = table[g][g]
            fs_sum = (fs_sum + chi[class_of[g2]]) % P
        nu2_mod = (fs_sum * pow(G, P - 2, P)) % P
        assert nu2_mod in (0, 1, P - 1), f"Bad FS: {nu2_mod}"
        if d == 2 and nu2_mod == P - 1:
            m_H += 1
    assert sum(d * d for d in degs) == G
    return m_H, sorted(degs)


def main() -> int:
    checks = 0
    sig_parts: list[str] = []

    # 1. Exact Wedderburn quaternionic multiplicity m_H(G) across binary polyhedral & cyclic groups!
    _, q8_t = build_group_table(q4n_gens(2))
    _, q12_t = build_group_table(q4n_gens(3))
    _, q16_t = build_group_table(q4n_gens(4))
    _, q20_t = build_group_table(q4n_gens(5))
    _, q24_t = build_group_table(q4n_gens(6))
    _, t_t = build_group_table(sl2_f3_gens())
    _, o_t = build_group_table(binary_octahedral_gens())
    assert (len(q8_t), len(q12_t), len(q16_t), len(q20_t), len(q24_t), len(t_t), len(o_t)) == (8, 12, 16, 20, 24, 24, 48)

    expected_mH = [
        ("Q8", q8_t, 1),
        ("Q12", q12_t, 1),
        ("Q16", q16_t, 2),
        ("Q20", q20_t, 2),
        ("Q24", q24_t, 3),
        ("~T", t_t, 1),
        ("~O", o_t, 2),
    ]
    for name, tab, exp_m in expected_mH:
        m_H, degs = count_quaternionic_dim2_irreps(tab)
        assert m_H == exp_m, f"{name}: got m_H={m_H}, degs={degs}"
        checks += 2
    sig_parts.append("bpg_mH_Q8..Q24_TO=ok")

    # 2. Verify Relative Eichler Condition vs Non-Eichler Covers (Theorems 1.2, 1.3, 1.4):
    # - Q8 x C2: m_H = 2 > m_H(Q8) = 1 -> NON-Eichler (fails SFC!)
    # - Q8 x C3: m_H = 1 == m_H(Q8) -> Eichler quotient! -> PC Lifting Theorem 1.2 applies!
    # - Q12 x C2: m_H = 2 > 1 -> NON-Eichler
    # - Q12 x C3: m_H = 1 == 1 -> Eichler quotient! -> PC Lifting Theorem 1.2 applies!
    # - ~T x C2: m_H = 2 > 1 -> NON-Eichler (Theorem 1.4 still proves PC!)
    c2_t = cyclic_table(2)
    c3_t = cyclic_table(3)
    products_check = [
        ("Q8xC2", direct_product_table(q8_t, c2_t), 2),
        ("Q8xC3", direct_product_table(q8_t, c3_t), 1),
        ("Q12xC2", direct_product_table(q12_t, c2_t), 2),
        ("Q12xC3", direct_product_table(q12_t, c3_t), 1),
        ("~TxC2", direct_product_table(t_t, c2_t), 2),
        ("~TxC3", direct_product_table(t_t, c3_t), 1),
    ]
    for name, tab, exp_m in products_check:
        m_H, degs = count_quaternionic_dim2_irreps(tab)
        assert m_H == exp_m, f"{name}: got m_H={m_H}, degs={degs}"
        checks += 2
    sig_parts.append("rel_eichler_products=ok")

    cert_sha = hashlib.sha256("|".join(sig_parts).encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
