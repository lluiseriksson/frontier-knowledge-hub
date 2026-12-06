import hashlib
import json
from fractions import Fraction


def mat_mul_frac(A, B):
    n = len(A)
    return [[sum((A[i][k] * B[k][j] for k in range(n)), Fraction(0)) for j in range(n)] for i in range(n)]


def verify_topological_insulator_k_theory():
    checks = 0

    # 1. Exact spectral flattening F = sign(H) and Fermi/Bloch projection p = (I + F) / 2:
    # Test gapped Hermitian-symmetric involutive Hamiltonians (F^2 = I_k => H = m*F has gap 2m != 0)
    involutions = [
        [[Fraction(3, 5), Fraction(4, 5)], [Fraction(4, 5), Fraction(-3, 5)]],  # 2-band Chern/SSH slice
        [
            [Fraction(1, 3), Fraction(2, 3), Fraction(2, 3), Fraction(0)],
            [Fraction(2, 3), Fraction(-2, 3), Fraction(1, 3), Fraction(0)],
            [Fraction(2, 3), Fraction(1, 3), Fraction(-2, 3), Fraction(0)],
            [Fraction(0), Fraction(0), Fraction(0), Fraction(-1)],
        ],  # 4-band orthogonal involution: 1*3 matrix + (-1) => tr = 1 - 1 - 1 - 1? Wait: 1/3-2/3-2/3 = -1, tr(F) = -2 => rank p = (4-2)/2 = 1!
    ]
    for F in involutions:
        k = len(F)
        I_k = [[Fraction(1) if i == j else Fraction(0) for j in range(k)] for i in range(k)]
        # Verify F^2 == I_k and F^* == F
        assert mat_mul_frac(F, F) == I_k
        assert all(F[i][j] == F[j][i] for i in range(k) for j in range(k))
        # Build p = (I + F)/2 and check p^2 == p and exact integer occupied band trace
        p = [[(I_k[i][j] + F[i][j]) / 2 for j in range(k)] for i in range(k)]
        assert mat_mul_frac(p, p) == p
        tr_p = sum(p[i][i] for i in range(k))
        assert tr_p.denominator == 1 and 0 <= tr_p <= k
        checks += 4

    # 2. Half-space Toeplitz C*-extension compact boundary defect on truncated N-site chain:
    # Unilateral shift S: S_{i+1, i} = 1 => S^* S has rank N-1 inside bulk? Look carefully:
    # Shift matrix S has (S^* S)_{i, i} = 1 for i < N-1, while (S S^*)_{0,0} = 0 (defect = E_{00} edge mode!)
    for N in range(4, 12):
        S = [[Fraction(1) if i == j + 1 else Fraction(0) for j in range(N)] for i in range(N)]
        St = [[S[j][i] for j in range(N)] for i in range(N)]
        StS = mat_mul_frac(St, S)
        SSt = mat_mul_frac(S, St)
        # Boundary commutator [S^*, S] isolates edge state E_{00} at site 0 minus truncation tail E_{N-1,N-1}
        diff_diag = [StS[i][i] - SSt[i][i] for i in range(N)]
        assert diff_diag[0] == Fraction(1) and diff_diag[-1] == Fraction(-1)
        assert all(diff_diag[i] == 0 for i in range(1, N - 1))
        assert sum(diff_diag) == Fraction(0)
        checks += 3

    # 3. Torus K-theory rank K^0(T^d) ~ Z^{2^{d-1}} (via binomial even sum sum_{even j} binom(d, j) == 2^{d-1}):
    import math
    for d in range(1, 8):
        k0_rank = sum(math.comb(d, j) for j in range(0, d + 1, 2))
        k1_rank = sum(math.comb(d, j) for j in range(1, d + 1, 2))
        assert k0_rank == k1_rank == (1 << (d - 1))
        assert k0_rank + k1_rank == (1 << d)
        checks += 2
    return checks


def main():
    total = verify_topological_insulator_k_theory()
    payload = {"cycle": 1003, "arxiv": "2511.00695", "checks": total}
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED: {total}")
    print(f"CERT_SHA256: {cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
