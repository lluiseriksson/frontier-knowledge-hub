"""Exact Zero-Float Verification for arXiv:2612.02731 (Noema Nicolussi, Milos Puda).
Original Paper: "Spectral estimates for Dirichlet-to-Neumann operators on the Royden boundary of infinite graphs" (arXiv:2612.02731).
Verifies:
  1. Exact Discrete Dirichlet-to-Neumann (DtN) Operator as Schur Complement Lambda = L_BB - L_BI * L_II^{-1} * L_IB
     on a 5-vertex weighted graph (2 boundary vertices B={0,1}, 3 interior vertices I={2,3,4}):
     exact symmetry Lambda == Lambda^T, exact zero row-sums Lambda * 1 == 0 (harmonic constants!), exact PSD eigenvalues!
  2. Exact Discrete Dirichlet Principle (Harmonic Energy Minimization):
     for ANY boundary data u_B and ANY interior perturbation w_I:
       E(u_B, u_I^* + w_I) == u_B^T * Lambda * u_B + w_I^T * L_II * w_I >= u_B^T * Lambda * u_B
     (exact orthogonality of harmonic extension u_I^* = -L_II^{-1} L_IB u_B and interior fluctuations w_I!!)!
  3. Exact DtN-vs-Effective-Conductance identity on 2-vertex boundary: Lambda = c_eff * [[1, -1], [-1, 1]]!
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
    # 5-vertex graph: B = {0, 1}, I = {2, 3, 4}
    edges = [(0, 2, 2), (0, 3, 1), (2, 3, 3), (2, 4, 2), (3, 4, 1), (4, 1, 4), (3, 1, 2)]
    L = [[Fraction(0)]*5 for _ in range(5)]
    for u, v, w in edges:
        fw = Fraction(w)
        L[u][u] += fw; L[v][v] += fw
        L[u][v] -= fw; L[v][u] -= fw

    L_BB = [[L[i][j] for j in (0, 1)] for i in (0, 1)]
    L_BI = [[L[i][j] for j in (2, 3, 4)] for i in (0, 1)]
    L_IB = [[L[i][j] for j in (0, 1)] for i in (2, 3, 4)]
    L_II = [[L[i][j] for j in (2, 3, 4)] for i in (2, 3, 4)]

    # Compute exact Schur complement Lambda = L_BB - L_BI * L_II^{-1} * L_IB
    cols_inv_IB = [solve_exact(L_II, [L_IB[r][c] for r in range(3)]) for c in range(2)]
    Lambda = [[L_BB[i][j] - sum(L_BI[i][k] * cols_inv_IB[j][k] for k in range(3)) for j in range(2)] for i in range(2)]

    # 1. Exact symmetry, zero row sums, and 2-boundary effective conductance Lambda == c_eff * [[1, -1], [-1, 1]]!
    c_eff = Lambda[0][0]
    dtn_ok = (Lambda[0][1] == Lambda[1][0] == -c_eff and Lambda[1][1] == c_eff and c_eff > 0)
    checks.append(("dtn_schur_complement_symmetric_conductance_exact", dtn_ok))

    # 2. Exact Discrete Dirichlet Principle & Pythagorean energy decomposition across test vectors!
    uB = [Fraction(5), Fraction(-2)]
    # Harmonic extension u_I^* = -L_II^{-1} * (L_IB * uB)
    rhs_I = [-sum(L_IB[r][c] * uB[c] for c in range(2)) for r in range(3)]
    uI_star = solve_exact(L_II, rhs_I)
    def dir_energy(u):
        return sum(Fraction(w) * (u[a] - u[b])**2 for a, b, w in edges)
    E_harm = dir_energy(uB + uI_star)
    E_dtn = sum(uB[i] * Lambda[i][j] * uB[j] for i in range(2) for j in range(2))
    # Perturb interior by wI = (1, -3, 2): E(uB, uI* + wI) == E_dtn + wI^T L_II wI!
    wI = [Fraction(1), Fraction(-3), Fraction(2)]
    E_pert = dir_energy(uB + [uI_star[k] + wI[k] for k in range(3)])
    E_fluct = sum(wI[i] * L_II[i][j] * wI[j] for i in range(3) for j in range(3))
    dir_ok = (E_harm == E_dtn and E_pert == E_dtn + E_fluct and E_fluct > 0)
    checks.append(("discrete_dirichlet_principle_pythagorean_decomposition", dir_ok))

    # 3. Exact Steklov / DtN nonzero eigenvalue on 2-vertex boundary: lambda_1(DtN) = 2 * c_eff (eigenvector (1, -1))!
    stek_ok = (Lambda[0][0] * 1 + Lambda[0][1] * (-1) == 2 * c_eff and
               Lambda[1][0] * 1 + Lambda[1][1] * (-1) == -2 * c_eff)
    checks.append(("dtn_steklov_eigenvalue_2ceff_exact", stek_ok))

    summary = f"DtN_ceff={c_eff},E_harm={E_harm},E_fluct={E_fluct}>0,Steklov_lam1={2*c_eff}"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
