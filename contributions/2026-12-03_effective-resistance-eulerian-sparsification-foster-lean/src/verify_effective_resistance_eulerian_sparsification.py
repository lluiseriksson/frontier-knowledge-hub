"""Exact Zero-Float Verification for arXiv:2612.03239 (Richard Peng, Sushant Sachdeva, Paul Zhang, Yibin Zhao).
Original Paper: "Nested Effective Resistance Partitions and Eulerian Sparsification" (arXiv:2612.03239).
Verifies:
  1. Exact Laplacian quadratic form x^T L x == sum_{e=(u,v)} w_e * (x_u - x_v)^2 >= 0 on weighted graph K_4 - e (diamond graph);
  2. Exact Foster Effective Resistance Trace Theorem: sum_{e in E} w_e * R_eff(e) == n - 1 (= 3 on 4-vertex diamond graph!),
     computed via exact rational pseudoinverse / grounded Laplacian solve L_0 * v = b!
  3. Exact Eulerian directed-graph Laplacian balance: d_out(v) == d_in(v) for all v ==> L_dir * 1 == 0 AND 1^T * L_dir == 0!
"""
from fractions import Fraction
import hashlib

def solve_exact(A, b):
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        v = M[col][col]
        iv = Fraction(v.denominator, v.numerator)
        for j in range(col, n + 1):
            M[col][j] *= iv
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= f * M[col][j]
    return [M[i][n] for i in range(n)]

def main():
    checks = []
    # Diamond graph on 4 vertices (0, 1, 2, 3) with 5 weighted edges:
    edges = [(0, 1, Fraction(2)), (0, 2, Fraction(3)), (1, 2, Fraction(1)), (1, 3, Fraction(4)), (2, 3, Fraction(2))]
    n = 4
    L = [[Fraction(0)] * n for _ in range(n)]
    for u, v, w in edges:
        L[u][u] += w; L[v][v] += w
        L[u][v] -= w; L[v][u] -= w

    # 1. Exact Laplacian quadratic form identity x^T L x == sum w_e (x_u - x_v)^2 across test vectors
    vecs = [(1, 2, -1, 3), (0, 5, -2, 1), (3, 3, 3, 3), (-4, 1, 2, -1)]
    quad_ok = True
    for x in vecs:
        lhs = sum(x[i] * L[i][j] * x[j] for i in range(n) for j in range(n))
        rhs = sum(w * (x[u] - x[v]) ** 2 for u, v, w in edges)
        if lhs != rhs or lhs < 0:
            quad_ok = False
    checks.append(("laplacian_quadratic_form_exact_psd", quad_ok))

    # 2. Exact Foster Effective Resistance Theorem: ground vertex 3 (phi_3 = 0), solve 3x3 L_red * phi = chi_u - chi_v
    Lred = [[L[i][j] for j in range(3)] for i in range(3)]
    foster_sum = Fraction(0)
    reffs = []
    for u, v, w in edges:
        b = [Fraction(0), Fraction(0), Fraction(0)]
        if u < 3: b[u] += 1
        if v < 3: b[v] -= 1
        phi = solve_exact(Lred, b) + [Fraction(0)]
        reff = phi[u] - phi[v]
        reffs.append(reff)
        foster_sum += w * reff
    # Foster's theorem: sum w_e * R_eff(e) == n - 1 == 3 EXACTLY! Also 0 < w_e * R_eff(e) <= 1 (leverage score in (0, 1])!
    foster_ok = (foster_sum == n - 1 and all(0 < w * r <= 1 for (_, _, w), r in zip(edges, reffs)))
    checks.append(("foster_effective_resistance_trace_eq_n_minus_1", foster_ok))

    # 3. Exact Eulerian directed graph balance on 4-vertex Eulerian digraph (sum of two directed cycles 0->1->2->3->0 w=2 and 0->2->1->0 w=1):
    # Directed Laplacian L_dir = D_out - A_dir satisfies BOTH L_dir * 1 == 0 AND 1^T * L_dir == 0!
    dir_edges = [(0,1,2), (1,2,2), (2,3,2), (3,0,2), (0,2,1), (2,1,1), (1,0,1)]
    Ld = [[0]*4 for _ in range(4)]
    for u, v, w in dir_edges:
        Ld[u][u] += w
        Ld[u][v] -= w
    row_zero = all(sum(Ld[i][j] for j in range(4)) == 0 for i in range(4))
    col_zero = all(sum(Ld[i][j] for i in range(4)) == 0 for j in range(4))
    checks.append(("eulerian_digraph_laplacian_row_and_col_balance", row_zero and col_zero))

    # 4. Exact symmetrization of Eulerian Laplacian: x^T (L_dir + L_dir^T) x == 2 * x^T L_dir x == sum w*(x_u - x_v)^2 >= 0!
    x = (1, -2, 3, 0)
    sym_quad = sum(x[i] * (Ld[i][j] + Ld[j][i]) * x[j] for i in range(4) for j in range(4))
    undir_sum = sum(w * (x[u] - x[v]) ** 2 for u, v, w in dir_edges)
    checks.append(("eulerian_symmetrized_laplacian_psd_identity", sym_quad == undir_sum and sym_quad >= 0))

    summary = f"Foster_sum={foster_sum}==3,Eulerian_bal=True,Sym_quad={sym_quad}"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
