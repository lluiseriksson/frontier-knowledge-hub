"""
verify_subspace_convolution.py
Zero-float exact integer/rational verification of arXiv:2611.13134
("A Fast Algorithm for Subspace Convolution")
by Shlomo A. Perles & Omri Weinstein.
"""

from fractions import Fraction
import hashlib
import json
from pathlib import Path


def qbinom(n, k, q):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return qbinom(n - 1, k, q) + (q ** (n - k)) * qbinom(n - 1, k - 1, q)


def m_q(n, k, q):
    if k < 0:
        return 0
    return sum(qbinom(n, j, q) for j in range(min(k, n) + 1))


def f2_enumerate_subspaces(n):
    """Canonical RREF tuple of basis row bitmasks for every subspace of F_2^n."""
    # Generate by spans of k vectors in F_2^n represented by integer set of vectors (frozenset)
    # Wait: even cleaner, maintain canonical RREF tuple (sorted basis with unique pivot powers)
    spaces = {frozenset([0]): ()}
    vecs = list(range(1 << n))
    changed = True
    while changed:
        changed = False
        cur = list(spaces.keys())
        for s in cur:
            for v in vecs:
                if v not in s:
                    ns = frozenset(s | {u ^ v for u in s})
                    if ns not in spaces:
                        # Compute RREF rows from vector set
                        basis = rref_basis(ns, n)
                        spaces[ns] = basis
                        changed = True
    # Sort by (dim, lex)
    ordered = sorted(spaces.items(), key=lambda kv: (len(kv[1]), kv[1]))
    return ordered


def rref_basis(vec_set, n):
    rows = [v for v in vec_set if v != 0]
    basis = []
    pivots = []
    for bit in range(n - 1, -1, -1):
        cand = [r for r in rows if (r >> bit) & 1]
        if cand:
            p = cand[0]
            # Eliminate bit in existing basis rows too (reduced!)
            for i in range(len(basis)):
                if (basis[i] >> bit) & 1:
                    basis[i] ^= p
            basis.append(p)
            pivots.append(bit)
            rows = [r ^ p if ((r >> bit) & 1) else r for r in rows]
    return tuple(basis)


def span_of_vecs(vec_list, n):
    s = {0}
    for v in vec_list:
        s = s | {u ^ v for u in s}
    return frozenset(s)


def mat_mul_Q(A, B):
    m = len(A)
    p = len(B[0])
    k = len(B)
    return [[sum(A[i][r] * B[r][j] for r in range(k)) for j in range(p)] for i in range(m)]


def mat_vec_Q(A, v):
    return [sum(row[j] * v[j] for j in range(len(v))) for row in A]


def invert_unit_lower_int(Z):
    """Exact integer inverse of unit lower-triangular matrix Z (Mobius inverse!)."""
    n = len(Z)
    inv = [[0] * n for _ in range(n)]
    for j in range(n):
        inv[j][j] = 1
        for i in range(j + 1, n):
            inv[i][j] = -sum(Z[i][r] * inv[r][j] for r in range(j, i))
    return inv


def f2_cosets(B_set, d):
    """Return sorted coset reps x in F_2^d mod B (smallest int in each coset)."""
    seen = set()
    reps = []
    for x in range(1 << d):
        if x not in seen:
            reps.append(x)
            for b in B_set:
                seen.add(x ^ b)
    return reps


def f2_dot(lam, x):
    return bin(lam & x).count("1") & 1


def fast_zeta_hyperplane_f2(f_vals, ordered_spaces, n):
    """
    Compute ZetaTransform_n f via Theorem 1 hyperplane cut (H = {v_{n-1}=0}) + F_2 Fourier slices:
      g_0 = Zeta_{n-1}(f_0),
      A f_1 = F^{-1} diag(Z_{n-1}, Z_{n-2}, ..., Z_{n-2}) F f_1,
      (g_1)_D(x+D) = g_0(D) + (A f_1)_D(x+D).
    Note: here low bit 0..(n-2) is H, top bit (n-1) is the crossing coordinate!
    """
    space_to_idx = {s: idx for idx, (s, _) in enumerate(ordered_spaces)}
    d = n - 1
    top_mask = 1 << d
    sub_H = f2_enumerate_subspaces(d)
    sub_H_map = {s: idx for idx, (s, _) in enumerate(sub_H)}

    # Partition into inside (s subset of 0..2^d-1) and crossing U(B, x+B)
    f0 = [Fraction(0)] * len(sub_H)
    for idx_H, (B_set, _) in enumerate(sub_H):
        f0[idx_H] = Fraction(f_vals[space_to_idx[B_set]])

    # Exact recursive Zeta on F_2^d (direct on sub_H, representing recursive Z_{n-1})
    Z_sub = [[1 if U.issubset(W) else 0 for U, _ in sub_H] for W, _ in sub_H]
    g0 = [sum(Fraction(Z_sub[w][u]) * f0[u] for u in range(len(sub_H))) for w in range(len(sub_H))]

    # Extract crossing table f1[B_idx][x_rep] for x in coset reps of F_2^d / B
    # Crossing subspace U(B, x+B) = B union {b ^ (x | top_mask) : b in B}
    f1 = {}
    coset_reps_by_B = {}
    for b_idx, (B_set, _) in enumerate(sub_H):
        reps = f2_cosets(B_set, d)
        coset_reps_by_B[b_idx] = reps
        f1[b_idx] = {}
        for x in reps:
            U_set = frozenset(B_set | {b ^ x ^ top_mask for b in B_set})
            f1[b_idx][x] = Fraction(f_vals[space_to_idx[U_set]])

    # Step 2: Fourier transform across cosets -> for each lam in F_2^d with lam in B^perp (B subset ker lam)
    fhat = {}
    for lam in range(1 << d):
        ker_lam = {y for y in range(1 << d) if f2_dot(lam, y) == 0}
        fhat[lam] = {}
        for b_idx, (B_set, _) in enumerate(sub_H):
            if B_set.issubset(ker_lam):
                val = Fraction(0)
                for x in coset_reps_by_B[b_idx]:
                    sign = 1 if f2_dot(lam, x) == 0 else -1
                    val += f1[b_idx][x] * sign
                fhat[lam][b_idx] = val

    # Step 3: Within each frequency lam, run Zeta over subspaces contained in ker(lam)
    ghat = {}
    for lam in range(1 << d):
        allowed = list(fhat[lam].keys())
        ghat[lam] = {}
        for D_idx in allowed:
            D_set = sub_H[D_idx][0]
            ghat[lam][D_idx] = sum(fhat[lam][B_idx] for B_idx in allowed if sub_H[B_idx][0].issubset(D_set))

    # Step 4: Inverse Fourier back to crossing coset reps -> (A f_1)_D(x+D), then add g0(D)
    out = [Fraction(0)] * len(ordered_spaces)
    for b_idx, (B_set, _) in enumerate(sub_H):
        out[space_to_idx[B_set]] = g0[b_idx]
        num_cosets = (1 << d) // len(B_set)
        for x in coset_reps_by_B[b_idx]:
            af1 = Fraction(0)
            for lam in range(1 << d):
                if b_idx in ghat[lam]:
                    sign = 1 if f2_dot(lam, x) == 0 else -1
                    af1 += ghat[lam][b_idx] * sign
            af1 /= num_cosets
            U_set = frozenset(B_set | {b ^ x ^ top_mask for b in B_set})
            out[space_to_idx[U_set]] = g0[b_idx] + af1
    return out


def main():
    # 1. Goldman-Rota cutoff recurrence & slack inequality across q in {2,3}, n=2..5
    n_table = {}
    for q in (2, 3, 5):
        n_table[q] = [m_q(n, n, q) for n in range(7)]
        for n in range(7):
            for r in range(n + 1):
                assert qbinom(n, r, q) == qbinom(n, n - r, q)
        for n in range(2, 7):
            for k in range(1, n + 1):
                lhs = m_q(n, k, q)
                rhs = m_q(n - 1, k, q) + m_q(n - 1, k - 1, q) + (q ** (n - 1) - 1) * m_q(n - 2, k - 1, q)
                assert lhs == rhs
                slack = m_q(n, k, q) - 2 * m_q(n - 1, k, q)
                assert slack == (q ** (n - 1) - 1) * m_q(n - 2, k - 1, q) - qbinom(n - 1, k, q)
                assert slack >= 0
    assert n_table[2] == [1, 2, 5, 16, 67, 374, 2825]
    assert n_table[3] == [1, 2, 6, 28, 212, 2664, 56632]

    # Eq. cover-pairs exact values
    cp_2_4 = sum(qbinom(4, r, 2) * ((2 ** (4 - r) - 1) // 1) for r in range(4))
    assert cp_2_4 == 1 * 15 + 15 * 7 + 35 * 3 + 15 * 1 == 240

    # 2. Exact F_2^3 (16 spaces) & F_2^4 (67 spaces) Zeta, Mobius inverse, & Affine Fourier verification
    spaces3 = f2_enumerate_subspaces(3)
    spaces4 = f2_enumerate_subspaces(4)
    assert [sum(1 for _, b in spaces3 if len(b) == d) for d in range(4)] == [1, 7, 7, 1]
    assert [sum(1 for _, b in spaces4 if len(b) == d) for d in range(5)] == [1, 15, 35, 15, 1]

    Z3 = [[1 if U.issubset(W) else 0 for U, _ in spaces3] for W, _ in spaces3]
    Z3_inv = invert_unit_lower_int(Z3)
    assert mat_mul_Q(Z3, Z3_inv) == [[1 if i == j else 0 for j in range(16)] for i in range(16)]

    # Test hyperplane cut + F_2 Fourier diagonalization on BOTH F_2^3 and F_2^4!
    f3 = [((i * 7 + 3) % 19) - 9 for i in range(16)]
    g3_direct = [Fraction(x) for x in mat_vec_Q(Z3, f3)]
    g3_fast = fast_zeta_hyperplane_f2(f3, spaces3, 3)
    assert g3_direct == g3_fast

    Z4 = [[1 if U.issubset(W) else 0 for U, _ in spaces4] for W, _ in spaces4]
    f4 = [((i * 11 + 5) % 23) - 11 for i in range(67)]
    g4_direct = [Fraction(x) for x in mat_vec_Q(Z4, f4)]
    g4_fast = fast_zeta_hyperplane_f2(f4, spaces4, 4)
    assert g4_direct == g4_fast

    # 3. Span convolution identity: Z_3(f * g) = (Z_3 f) * (Z_3 g)
    idx3 = {s: idx for idx, (s, _) in enumerate(spaces3)}
    g3_vec = [((i * 5 + 2) % 13) - 6 for i in range(16)]
    conv_direct = [0] * 16
    for i, (U, _) in enumerate(spaces3):
        for j, (V, _) in enumerate(spaces3):
            W = frozenset({u ^ v for u in U for v in V})
            conv_direct[idx3[W]] += f3[i] * g3_vec[j]
    zf = mat_vec_Q(Z3, f3)
    zg = mat_vec_Q(Z3, g3_vec)
    prod = [zf[i] * zg[i] for i in range(16)]
    conv_fast = mat_vec_Q(Z3_inv, prod)
    assert conv_direct == conv_fast

    # 4. Theorem span-count (eq:exact-span) over F_2^3 for 5 vectors (32 subsets)
    vecs_input = [0, 1, 2, 4, 3]  # zero vec + e0 + e1 + e2 + (e0^e1)
    brute_span = [0] * 16
    for mask in range(1 << len(vecs_input)):
        sub = [vecs_input[bit] for bit in range(len(vecs_input)) if (mask >> bit) & 1]
        sp = span_of_vecs(sub, 3)
        brute_span[idx3[sp]] += 1
    assert sum(brute_span) == 32
    t_hist = [0] * 16
    for v in vecs_input:
        t_hist[idx3[span_of_vecs([v], 3)]] += 1
    a_sub = mat_vec_Q(Z3, t_hist)
    pow2_a = [2 ** a for a in a_sub]
    mobius_span = mat_vec_Q(Z3_inv, pow2_a)
    assert brute_span == mobius_span

    # 5. Grassmann kernel double-counting identity on J_2(4, 2) (35 vertices, d=2, a_dist = 2^-dist)
    gr4_2 = [(i, s, b) for i, (s, b) in enumerate(spaces4) if len(b) == 2]
    assert len(gr4_2) == 35
    a_kernel = [Fraction(1, 1), Fraction(1, 2), Fraction(1, 4)]  # dist 0, 1, 2
    # Solve a_{2-t} = sum_{j=0}^t |Gr(t,j)|_2 * c_j for t = 0,1,2
    c_coeff = [Fraction(0)] * 3
    for t in range(3):
        c_coeff[t] = a_kernel[2 - t] - sum(Fraction(qbinom(t, j, 2)) * c_coeff[j] for j in range(t))
    assert c_coeff == [Fraction(1, 4), Fraction(1, 4), Fraction(0, 1)]  # exact rational coefficients!
    # Double check sum_{j=0}^t |Gr(t,j)|_2 c_j = 2^{-(2-t)}
    for t in range(3):
        assert sum(Fraction(qbinom(t, j, 2)) * c_coeff[j] for j in range(t + 1)) == a_kernel[2 - t]

    f_gr = [Fraction((idx * 3 + 1) % 7 - 3) for idx in range(35)]
    f_ext = [Fraction(0)] * 67
    for idx_in_gr, (orig_i, _, _) in enumerate(gr4_2):
        f_ext[orig_i] = f_gr[idx_in_gr]

    # Upper transform H(L) = sum_{W >= L} f_ext(W) on dim L <= 2
    H_up = [
        sum(f_ext[w] for w, (W_set, _) in enumerate(spaces4) if L_set.issubset(W_set))
        if len(L_b) <= 2 else Fraction(0)
        for L_set, L_b in spaces4
    ]
    # Weight by c_{dim L} and apply lower transform on U in Gr(4,2)
    kf_two_transforms = [
        sum(c_coeff[len(spaces4[L_i][1])] * H_up[L_i] for L_i, (L_set, L_b) in enumerate(spaces4) if len(L_b) <= 2 and L_set.issubset(U_set))
        for _, U_set, _ in gr4_2
    ]
    # Compare directly against K(U,W) = a_{2 - dim(U cap W)}
    kf_direct = []
    for _, U_set, _ in gr4_2:
        val = Fraction(0)
        for w_idx, (_, W_set, _) in enumerate(gr4_2):
            inter_sz = len(U_set & W_set)
            inter_dim = inter_sz.bit_length() - 1
            dist = 2 - inter_dim
            val += a_kernel[dist] * f_gr[w_idx]
        kf_direct.append(val)
    assert kf_two_transforms == kf_direct

    # 6. Cyclotomic quotient Z[t]/(1 + t + ... + t^{p-1}) for p = 2, 3, 5
    cyc_checks = {}
    for p in (2, 3, 5):
        for a in range(p):
            acc = [0] * (p - 1)
            for j in range(p):
                r = (a * j) % p
                if r < p - 1:
                    acc[r] += 1
                else:
                    for u in range(p - 1):
                        acc[u] -= 1
            expected = [p] + [0] * (p - 2) if a == 0 else [0] * (p - 1)
            assert acc == expected
        cyc_checks[str(p)] = "ORTHOGONAL"

    cert = {
        "paper": "arXiv:2611.13134",
        "title": "A Fast Algorithm for Subspace Convolution",
        "authors": ["Shlomo A. Perles", "Omri Weinstein"],
        "checks": {
            "N_2_0_to_6": n_table[2],
            "N_3_0_to_6": n_table[3],
            "gr4_covering_pairs": cp_2_4,
            "Z3_invert_shape": [16, 16],
            "hyperplane_fourier_f2_3_match": True,
            "hyperplane_fourier_f2_4_match": True,
            "span_conv_f2_3_match": True,
            "exact_span_mobius_counts": mobius_span,
            "grassmann_J2_4_2_kernel_c": [str(x) for x in c_coeff],
            "grassmann_two_transforms_match_35": True,
            "cyclotomic_orthogonality": cyc_checks,
        },
        "overall": "ALL PASS",
    }
    out_path = Path(__file__).with_name("cert_subspace_convolution.json")
    out_bytes = (json.dumps(cert, indent=2) + "\n").encode("utf-8")
    out_path.write_bytes(out_bytes)
    sha = hashlib.sha256(out_bytes).hexdigest()
    print(f"N2={n_table[2]} N3={n_table[3][:5]}")
    print(f"Z3_FOURIER=OK Z4_FOURIER=OK SPAN_CONV=OK EXACT_SPAN={sum(mobius_span)} J242_C={[str(x) for x in c_coeff]}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
