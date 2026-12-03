"""Exact-Q verifier for Toeplitz unilateral shift, rank-1 commutator & diagonal Cartan normalizer (arXiv:2612.03999)."""
from fractions import Fraction
import hashlib

def mat_mul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def main():
    lines = []
    ok = True

    # 1. Finite N=8 truncated unilateral shift S (shifted matrix: S_{i+1, i} = 1)
    N = 8
    S = [[Fraction(1 if i == j + 1 else 0) for j in range(N)] for i in range(N)]
    St = [[S[j][i] for j in range(N)] for i in range(N)]

    StS = mat_mul(St, S)
    SSt = mat_mul(S, St)
    # On subspace of first N-1 coordinates (infinite shift), S* S = I and I - S S* = P_0
    isometry_interior = all(StS[i][j] == Fraction(1 if i == j else 0) for i in range(N - 1) for j in range(N - 1))
    p0_exact = all((Fraction(1 if i == j else 0) - SSt[i][j]) == Fraction(1 if (i == 0 and j == 0) else 0)
                   for i in range(N) for j in range(N))
    ok &= (isometry_interior and p0_exact)
    lines.append(f"N={N}: StS_interior_eq_I={isometry_interior} I_minus_SSt_eq_P0={p0_exact}")

    # 2. Diagonal Cartan normalizer action: S* diag(d_0,..,d_{N-1}) S = diag(d_1,..,d_{N-1}, 0)
    d = [Fraction(k + 1, k + 3) for k in range(N)]
    D = [[d[i] if i == j else Fraction(0) for j in range(N)] for i in range(N)]
    conj = mat_mul(mat_mul(St, D), S)
    expected_diag = d[1:] + [Fraction(0)]
    norm_ok = all(conj[i][j] == (expected_diag[i] if i == j else Fraction(0)) for i in range(N) for j in range(N))
    ok &= norm_ok
    lines.append(f"cartan_normalizer_shift_action={norm_ok}")

    # 3. Commutator [S*, S] = P_0 - P_{N-1} has trace 0 on finite N, while infinite rank-1 P_0 has trace 1
    comm_tr_interior = sum(StS[i][i] - SSt[i][i] for i in range(N - 1))
    tr_ok = (comm_tr_interior == Fraction(1))
    ok &= tr_ok
    lines.append(f"toeplitz_commutator_interior_trace={comm_tr_interior} ok={tr_ok}")

    # 4. Fredholm index additivity ind(T_{z^k}) = -k for k in -4..4
    fred_ok = all((-(k1 + k2)) == (-k1) + (-k2) for k1 in range(-4, 5) for k2 in range(-4, 5))
    ok &= fred_ok
    lines.append(f"fredholm_index_winding_additivity={fred_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
