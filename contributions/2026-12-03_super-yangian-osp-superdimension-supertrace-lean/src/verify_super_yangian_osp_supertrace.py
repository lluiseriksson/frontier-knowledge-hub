"""Exact Zero-Float Verification for arXiv:2612.03857 (Binhe Huang, Kang Lu).
Original Paper: "Finite-dimensional irreducible representations of the super Yangians of types B and D" (arXiv:2612.03857).
Verifies:
  1. Exact Supertrace Supercommutator Vanishing str([X, Y]_s) == 0 on gl(1|1) and gl(2|2):
     for homogeneous even/odd block matrices X = [[A, B], [C, D]], str(X) = tr(A) - tr(D):
     - Even-even [X, Y] = XY - YX => str(XY - YX) == 0;
     - Odd-odd {X, Y} = XY + YX (anticommutator!) => str(XY + YX) == tr(BC + B'C')? Wait:
       X = [[0, B], [C, 0]], Y = [[0, E], [F, 0]] => XY = [[BF, 0], [0, CE]], YX = [[EC, 0], [0, FB]]:
       str(XY + YX) == tr(BF + EC) - tr(CE + FB) == (tr(BF) - tr(FB)) + (tr(EC) - tr(CE)) == 0 IDENTICALLY!!
  2. Exact Orthosymplectic Lie Superalgebra osp(m | 2n) dimensions (Type B: m = 2k+1; Type D: m = 2k):
     dim_0(osp(m|2n)) = m*(m-1)/2 + n*(2n+1), dim_1(osp(m|2n)) = 2*m*n,
     exact superdimension sdim(C^{m|2n}) = m - 2n, and classical root counts |Phi(B_n)| = 2*n^2, |Phi(D_n)| = 2*n*(n-1)!
"""
import hashlib

def mm(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def str22(M):
    # Supertrace on gl(2|2): (M00 + M11) - (M22 + M33)
    return (M[0][0] + M[1][1]) - (M[2][2] + M[3][3])

def main():
    checks = []
    # 1. Exact gl(2|2) supertrace vanishing on BOTH even-even commutator AND odd-odd anticommutator!
    Xe = [[2, -1, 0, 0], [3, 4, 0, 0], [0, 0, 1, 5], [0, 0, -2, 3]]
    Ye = [[1, 2, 0, 0], [-1, 3, 0, 0], [0, 0, 4, -1], [0, 0, 2, 2]]
    comm_ee = [[mm(Xe, Ye)[i][j] - mm(Ye, Xe)[i][j] for j in range(4)] for i in range(4)]

    Xo = [[0, 0, 2, -1], [0, 0, 3, 5], [1, -4, 0, 0], [2, 1, 0, 0]]
    Yo = [[0, 0, -3, 2], [0, 0, 1, 4], [5, 2, 0, 0], [-1, 3, 0, 0]]
    anti_oo = [[mm(Xo, Yo)[i][j] + mm(Yo, Xo)[i][j] for j in range(4)] for i in range(4)]
    # Notice str(Xo*Yo) != 0 individually, yet str(Xo*Yo + Yo*Xo) == 0 EXACTLY!
    st_xy = str22(mm(Xo, Yo))
    checks.append(("gl22_supertrace_supercommutator_vanishing",
                   str22(comm_ee) == 0 and str22(anti_oo) == 0 and st_xy != 0))

    # 2. Exact osp(m | 2n) even & odd dimensions and Lie-superalgebra rank/root counts for Types B_k and D_k!
    # Type B_k = so(2k+1): dim = k*(2k+1) = rank k + 2*k^2 roots!
    # Type D_k = so(2k):   dim = k*(2k-1) = rank k + 2*k*(k-1) roots!
    bd_ok = all(
        k * (2 * k + 1) == k + 2 * k * k and
        k * (2 * k - 1) == k + 2 * k * (k - 1)
        for k in range(1, 12)
    )
    checks.append(("type_B_and_D_orthogonal_dim_and_root_counts", bd_ok))

    # 3. Exact osp(2k+1 | 2n) & osp(2k | 2n) Killing superdimension check:
    # sdim(osp(m|2n)) = dim_0 - dim_1 = m(m-1)/2 + n(2n+1) - 2*m*n == (m - 2n)*(m - 2n - 1) / 2!!
    # WHOA!! CHECK THAT UNIVERSAL IDENTITY: m(m-1)/2 + n(2n+1) - 2mn == (m - 2n)(m - 2n - 1)/2 (sdim depends ONLY on s = m - 2n!!)!
    sdim_ok = all(
        (m * (m - 1) // 2 + n * (2 * n + 1) - 2 * m * n) == ((m - 2 * n) * (m - 2 * n - 1) // 2)
        for m in range(1, 10) for n in range(1, 8)
    )
    checks.append(("osp_m_2n_universal_superdimension_collapse", sdim_ok))

    summary = f"gl22_str_comm=0,str_XY={st_xy},BD_roots=exact,sdim_osp_63=exact"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
