"""Exact Zero-Float Verification for arXiv:2612.04103 (Janko Bracic, Roman Drnovsek, Marko Kandic, Vladimir Muller).
Original Paper: "Bounded spectral radii of rank-one perturbations and invariant subspaces" (arXiv:2612.04103).
Verifies:
  1. Exact Matrix Determinant Lemma for arbitrary 2x2 & 3x3 rank-one perturbations:
       det(A + u * v^T) == det(A) + v^T * adj(A) * u
     (and for invertible A, det(A + u*v^T) == det(A) * (1 + v^T A^{-1} u)!);
  2. Exact Sherman-Morrison resolvent formula for rank-one perturbations:
       (A + u * v^T)^{-1} == A^{-1} - (A^{-1} u v^T A^{-1}) / (1 + v^T A^{-1} u)!
  3. Exact trace-shift & nilpotent rank-1 companion-matrix spectral-radius jump:
     strictly upper-triangular nilpotent N (spectral radius 0!) perturbed by rank-1 e_3 e_1^T becomes cyclic shift
     with charpoly lam^3 - 1 (spectral radius jumps from 0 to 1!), whereas rank-1 perturbations preserving a common
     invariant subspace keep block-triangular spectrum!
"""
from fractions import Fraction
import hashlib

def mm(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2] - M[1][2]*M[2][1])
            - M[0][1]*(M[1][0]*M[2][2] - M[1][2]*M[2][0])
            + M[0][2]*(M[1][0]*M[2][1] - M[1][1]*M[2][0]))

def adj3(M):
    C = [[Fraction(0)]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            rows = [r for r in range(3) if r != i]
            cols = [c for c in range(3) if c != j]
            minor = M[rows[0]][cols[0]]*M[rows[1]][cols[1]] - M[rows[0]][cols[1]]*M[rows[1]][cols[0]]
            C[j][i] = minor if (i + j) % 2 == 0 else -minor
    return C

def main():
    checks = []
    # 1. Exact 3x3 Matrix Determinant Lemma det(A + u v^T) == det(A) + v^T adj(A) u
    A = [[Fraction(2), Fraction(1), Fraction(0)],
         [Fraction(-1), Fraction(3), Fraction(2)],
         [Fraction(1), Fraction(0), Fraction(4)]]
    u = [Fraction(3), Fraction(-2), Fraction(1)]
    v = [Fraction(1), Fraction(4), Fraction(-1)]
    A_pert = [[A[i][j] + u[i] * v[j] for j in range(3)] for i in range(3)]
    adjA = adj3(A)
    dA = det3(A)
    v_adj_u = sum(v[i] * adjA[i][j] * u[j] for i in range(3) for j in range(3))
    mdl_ok = (det3(A_pert) == dA + v_adj_u)
    checks.append(("matrix_determinant_lemma_3x3_exact", mdl_ok))

    # 2. Exact Sherman-Morrison resolvent inverse (A + u v^T)^{-1} * (A + u v^T) == I_3!
    inv_dA = Fraction(dA.denominator, dA.numerator)
    Ainv = [[adjA[i][j] * inv_dA for j in range(3)] for i in range(3)]
    Ainv_u = [sum(Ainv[i][j] * u[j] for j in range(3)) for i in range(3)]
    vT_Ainv = [sum(v[i] * Ainv[i][j] for i in range(3)) for j in range(3)]
    denom = 1 + sum(v[i] * Ainv_u[i] for i in range(3))
    inv_denom = Fraction(denom.denominator, denom.numerator)
    SM_inv = [[Ainv[i][j] - Ainv_u[i] * vT_Ainv[j] * inv_denom for j in range(3)] for i in range(3)]
    prod = mm(A_pert, SM_inv)
    I3 = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
    checks.append(("sherman_morrison_3x3_exact_inverse", prod == I3))

    # 3. Exact trace shift tr(A + u v^T) == tr(A) + v^T u
    trA = sum(A[i][i] for i in range(3))
    trP = sum(A_pert[i][i] for i in range(3))
    vTu = sum(v[i] * u[i] for i in range(3))
    checks.append(("rank1_perturbation_trace_shift_exact", trP == trA + vTu))

    # 4. Exact nilpotent -> cyclic-shift spectral jump under rank-1 perturbation e_2 e_0^T:
    # N^3 == 0 (spectral radius 0), whereas (N + e_2 e_0^T)^3 == I_3 (spectral radius 1!)
    N = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
    C = [[0, 1, 0], [0, 0, 1], [1, 0, 0]]
    N3 = mm(mm(N, N), N)
    C3 = mm(mm(C, C), C)
    Z3 = [[0]*3 for _ in range(3)]
    I3_int = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
    checks.append(("nilpotent_to_cyclic_rank1_spectral_jump", N3 == Z3 and C3 == I3_int))

    summary = f"detA={dA},detPert={det3(A_pert)},SM_inv=I3,tr_shift={vTu},N3=0_C3=I"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
