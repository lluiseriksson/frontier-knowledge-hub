# -*- coding: utf-8 -*-
r"""Pure-stdlib zero-float verifier for arXiv:2611.24050 (Chunlin Wang):
On p-adic asymptotic formulas for slope factors of L-functions of toric exponential sums.
Uses exact rational arithmetic (Fraction, zero floats) and exact p-adic valuations v_p
to verify Theorem 1.1 (Schur-complement quotient D_i^(a) and p-adic contraction rate)
and Theorem 1.2 (periodic specialization cancellation Phi_{i,x}^(a) and characteristic factor).
"""

from __future__ import annotations

import hashlib
from fractions import Fraction


def vp_int(n: int, p: int) -> int:
    if n == 0:
        return 10**9
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def vp(q: Fraction, p: int) -> int:
    if q == 0:
        return 10**9
    return vp_int(q.numerator, p) - vp_int(q.denominator, p)


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    m, k, n = len(A), len(B), len(B[0])
    return [[sum(A[i][r] * B[r][j] for r in range(k)) for j in range(n)] for i in range(m)]


def mat_sub(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_inv(A: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(A)
    aug = [A[i][:] + [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = -1
        for r in range(c, n):
            if aug[r][c] != 0:
                piv = r
                break
        if piv == -1:
            raise ValueError("Singular matrix")
        aug[c], aug[piv] = aug[piv], aug[c]
        inv_v = Fraction(1) / aug[c][c]
        aug[c] = [x * inv_v for x in aug[c]]
        for r in range(n):
            if r != c and aug[r][c] != 0:
                fac = aug[r][c]
                aug[r] = [aug[r][j] - fac * aug[c][j] for j in range(2 * n)]
    return [row[n:] for row in aug]


def mat_det(A: list[list[Fraction]]) -> Fraction:
    n = len(A)
    M = [row[:] for row in A]
    det = Fraction(1)
    for c in range(n):
        piv = -1
        for r in range(c, n):
            if M[r][c] != 0:
                piv = r
                break
        if piv == -1:
            return Fraction(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = -det
        pv = M[c][c]
        det *= pv
        for r in range(c + 1, n):
            if M[r][c] != 0:
                fac = M[r][c] / pv
                for j in range(c, n):
                    M[r][j] -= fac * M[c][j]
    return det


def block_ranges(sizes: list[int]) -> list[tuple[int, int]]:
    ranges = []
    cur = 0
    for h in sizes:
        ranges.append((cur, cur + h))
        cur += h
    return ranges


def submatrix(A, r0, r1, c0, c1):
    return [A[i][c0:c1] for i in range(r0, r1)]


def schur_complement(A: list[list[Fraction]], sizes: list[int], i: int) -> list[list[Fraction]]:
    ranges = block_ranges(sizes)
    r0, r1 = ranges[i]
    if i == 0:
        return submatrix(A, r0, r1, r0, r1)
    prev_end = r0
    A_ii = submatrix(A, r0, r1, r0, r1)
    A_il = submatrix(A, r0, r1, 0, prev_end)
    A_ll = submatrix(A, 0, prev_end, 0, prev_end)
    A_li = submatrix(A, 0, prev_end, r0, r1)
    corr = mat_mul(mat_mul(A_il, mat_inv(A_ll)), A_li)
    return mat_sub(A_ii, corr)


def twisted_block_lu(A: list[list[Fraction]], sizes: list[int]):
    """Unique factorization A = J * K where J is lower block unitriangular
    and K is upper block triangular (for square block matrix A with invertible leading minors).
    """
    n = len(A)
    k = len(sizes)
    ranges = block_ranges(sizes)
    J = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    K = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    # Column-block-by-column-block Gaussian elimination on blocks!
    cur = [row[:] for row in A]
    for bi in range(k):
        r0, r1 = ranges[bi]
        piv_block = submatrix(cur, r0, r1, r0, r1)
        piv_inv = mat_inv(piv_block)
        # Copy block row r0..r1 from r0 onwards into K
        for r in range(r0, r1):
            for c in range(r0, n):
                K[r][c] = cur[r][c]
        # Eliminate blocks below bi
        for bj in range(bi + 1, k):
            s0, s1 = ranges[bj]
            sub_A = submatrix(cur, s0, s1, r0, r1)
            mult = mat_mul(sub_A, piv_inv)
            for rr in range(s1 - s0):
                for cc in range(r1 - r0):
                    J[s0 + rr][r0 + cc] = mult[rr][cc]
            # cur[s0:s1, r0:n] -= mult * cur[r0:r1, r0:n]
            tail_top = submatrix(cur, r0, r1, r0, n)
            upd = mat_mul(mult, tail_top)
            for rr in range(s1 - s0):
                for cc in range(n - r0):
                    cur[s0 + rr][r0 + cc] -= upd[rr][cc]
    return J, K


def charpoly_det_1_minus_T(M: list[list[Fraction]]) -> list[Fraction]:
    """Compute coefficients [1, c1, c2, ...] of det(I - T * M) using exact 2x2 or 1x1 or Leverrier."""
    m = len(M)
    if m == 1:
        return [Fraction(1), -M[0][0]]
    if m == 2:
        tr = M[0][0] + M[1][1]
        dt = M[0][0] * M[1][1] - M[0][1] * M[1][0]
        return [Fraction(1), -tr, dt]
    raise NotImplementedError


def make_sigma_matrix(sizes: list[int], p: int, lam: int, pow_p: int) -> list[list[Fraction]]:
    """Construct block matrix B^(sigma^pow_p) with B = (p^j B_{ij}) satisfying ordinary minors."""
    n = sum(sizes)
    lam_s = pow(lam, pow(p, pow_p)) if pow_p < 3 else lam  # exact integer or mod-p^M specialization
    # Better: pass scalar x_val directly! Let's compute exact polynomial or integer-valued periodic specialization mod p^M?
    # Even cleaner: rational specialization where sigma cycles x_0 -> x_1 -> ... -> x_{d-1} -> x_0 over Q!
    raise NotImplementedError


def eval_B_at(sizes: list[int], p: int, x_val: Fraction, c_shift: int) -> list[list[Fraction]]:
    """Ordinary block matrix B(x) = (p^j B_{ij}(x)) over Q with invertible leading minors mod p."""
    n = sum(sizes)
    B = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    ranges = block_ranges(sizes)
    for bi, (r0, r1) in enumerate(ranges):
        for bj, (c0, c1) in enumerate(ranges):
            scale = Fraction(p ** bj)
            for r in range(r0, r1):
                for c in range(c0, c1):
                    if bi == bj:
                        # Diagonal blocks invertible mod p: e.g. [[2+x, 1+c], [3, 5+x]] mod p
                        val = Fraction(2 + (r - r0) * 2 + (c - c0) + c_shift) + x_val if (r - r0 == c - c0) else Fraction(1 + (r - r0) + c_shift)
                        if bi == 1 and len(sizes) > 1 and (r - r0 == 0 and c - c0 == 0):
                            val = Fraction(3 + c_shift) + 2 * x_val
                    else:
                        # Off-diagonal non-zero coupling preserving unit minors
                        val = Fraction(1 + ((r + c + bi + bj + c_shift) % 3))
                    B[r][c] = scale * val
    return B


def run_periodic_test(p: int, sizes: list[int], x_cycle: list[Fraction], max_a: int, sig_parts: list[str]) -> int:
    """Verify Wang Theorems 1.1 and 1.2 for exact sigma-periodic orbit x_cycle of length d."""
    d = len(x_cycle)
    k = len(sizes) - 1
    n = sum(sizes)
    checks = 0

    def B_sigma(s: int) -> list[list[Fraction]]:
        idx = s % d
        return eval_B_at(sizes, p, x_cycle[idx], idx)

    # Check ordinary minor hypothesis delta_j(B) = p^{N_j} u_j with v_p(u_j) = 0
    for s in range(d):
        Bs = B_sigma(s)
        N_j = 0
        H_j = 0
        for j, hj in enumerate(sizes):
            H_j += hj
            N_j += j * hj
            minor = mat_det(submatrix(Bs, 0, H_j, 0, H_j))
            assert vp(minor, p) == N_j, f"Ordinary hypothesis failed at j={j}: vp={vp(minor,p)} != {N_j}"
            checks += 1

    # Iterated Frobenius matrices B_a^{(s)} := B^{(s)} B^{(s+1)} ... B^{(s+a-1)}
    # Notice B_a = B_a^{(0)} and (B_{a-1})^sigma = B_{a-1}^{(1)}!
    def iter_B(a: int, s: int) -> list[list[Fraction]]:
        if a == 0:
            return [[Fraction(1 if r == c else 0) for c in range(n)] for r in range(n)]
        M = B_sigma(s)
        for step in range(1, a):
            M = mat_mul(M, B_sigma(s + step))
        return M

    # Fixed-point iteration I_a^{(s)} = J(B^{(s)} * I_{a-1}^{(s+1)}) with I_0^{(s)} = Id
    # Store D_i^{(a, s)} = (K_a^{(s)})_{ii} across shifts s in 0..d-1 and a in 1..max_a+d
    I_seq: dict[tuple[int, int], list[list[Fraction]]] = {}
    D_seq: dict[tuple[int, int, int], list[list[Fraction]]] = {}
    ranges = block_ranges(sizes)
    for s in range(d):
        I_seq[(0, s)] = [[Fraction(1 if r == c else 0) for c in range(n)] for r in range(n)]

    for a in range(1, max_a + d):
        for s in range(d):
            prod_M = mat_mul(B_sigma(s), I_seq[(a - 1, (s + 1) % d)])
            J_a, K_a = twisted_block_lu(prod_M, sizes)
            I_seq[(a, s)] = J_a
            for i, (r0, r1) in enumerate(ranges):
                D_seq[(i, a, s)] = submatrix(K_a, r0, r1, r0, r1)
                # Theorem 1.1: D_i^{(a,s)} == SC_i(B_a^{(s)}) * SC_i(B_{a-1}^{(s+1)})^{-1} EXACTLY over Q!
                sc_num = schur_complement(iter_B(a, s), sizes, i)
                sc_den = schur_complement(iter_B(a - 1, (s + 1) % d), sizes, i)
                expected_D = mat_mul(sc_num, mat_inv(sc_den))
                assert D_seq[(i, a, s)] == expected_D, f"Thm 1.1 mismatch at i={i}, a={a}, s={s}"
                if sizes[i] == 1:
                    # Also check hat_Delta_i quotient
                    H_i = sum(sizes[:i + 1])
                    H_im1 = sum(sizes[:i])
                    Ba_s = iter_B(a, s)
                    Bam1_s1 = iter_B(a - 1, (s + 1) % d)
                    hd_num = mat_det(submatrix(Ba_s, 0, H_i, 0, H_i))
                    if i > 0:
                        hd_num /= mat_det(submatrix(Ba_s, 0, H_im1, 0, H_im1))
                    hd_den = mat_det(submatrix(Bam1_s1, 0, H_i, 0, H_i))
                    if i > 0:
                        hd_den /= mat_det(submatrix(Bam1_s1, 0, H_im1, 0, H_im1))
                    assert D_seq[(i, a, s)][0][0] == hd_num / hd_den
                checks += 1

    # Check Theorem 1.1 Cauchy p-adic rate: v_p(D_i^(a+1,0) - D_i^(a,0)) >= i + a
    for a in range(1, max_a):
        for i in range(k + 1):
            diff = mat_sub(D_seq[(i, a + 1, 0)], D_seq[(i, a, 0)])
            min_v = min(vp(diff[r][c], p) for r in range(sizes[i]) for c in range(sizes[i]))
            assert min_v >= i + a, f"Cauchy rate failed: v_p={min_v} < {i + a}"
            checks += 1

    # Check Theorem 1.2 periodic cancellation:
    # Phi_i^{(a)} = D_i^{(a+d-1, 0)} D_i^{(a+d-2, 1)} ... D_i^{(a, d-1)} == SC_i(B_{a+d-1}^{(0)}) * SC_i(B_{a-1}^{(0)})^{-1}
    for a in range(1, max_a + 1):
        for i in range(k + 1):
            Phi_prod = D_seq[(i, a + d - 1, 0)]
            for t in range(1, d):
                Phi_prod = mat_mul(Phi_prod, D_seq[(i, a + d - 1 - t, t % d)])
            rhs = mat_mul(
                schur_complement(iter_B(a + d - 1, 0), sizes, i),
                mat_inv(schur_complement(iter_B(a - 1, 0), sizes, i)),
            )
            assert Phi_prod == rhs, f"Thm 1.2 periodic cancellation mismatch at i={i}, a={a}"
            # Verify determinant slope: vp(det(Phi_prod)) == i * d * sizes[i]
            dt = mat_det(Phi_prod)
            assert vp(dt, p) == i * d * sizes[i]
            if a < max_a:
                # Verify weighted Gauss norm Cauchy bound between F^(a) and F^(a+1)
                Phi_next = mat_mul(
                    schur_complement(iter_B(a + d, 0), sizes, i),
                    mat_inv(schur_complement(iter_B(a, 0), sizes, i)),
                )
                F_a = charpoly_det_1_minus_T(Phi_prod)
                F_next = charpoly_det_1_minus_T(Phi_next)
                for m in range(len(F_a)):
                    # Weighted Gauss norm: v_p(g_m) - i * d * m >= a
                    assert vp(F_a[m] - F_next[m], p) - i * d * m >= a
            checks += 1

    sig_parts.append(f"p{p}_sizes={sizes}_d={d}_maxa={max_a}")
    return checks


def main() -> int:
    checks = 0
    sig_parts: list[str] = []

    # Test 1: p=5, 4x4 block sizes [1, 2, 1], degree-2 periodic orbit
    checks += run_periodic_test(5, [1, 2, 1], [Fraction(1, 3), Fraction(2, 7)], 4, sig_parts)
    # Test 2: p=7, 3x3 block sizes [1, 1, 1], degree-3 periodic orbit
    checks += run_periodic_test(7, [1, 1, 1], [Fraction(1, 2), Fraction(3, 5), Fraction(4, 9)], 4, sig_parts)
    # Test 3: p=11, 4x4 block sizes [2, 1, 1], degree-2 periodic orbit
    checks += run_periodic_test(11, [2, 1, 1], [Fraction(1, 3), Fraction(2, 3)], 3, sig_parts)

    cert_sha = hashlib.sha256("|".join(sig_parts).encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
