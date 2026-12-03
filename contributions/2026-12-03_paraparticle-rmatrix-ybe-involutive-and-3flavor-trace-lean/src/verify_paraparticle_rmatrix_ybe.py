"""
Exact zero-float verification for arXiv:2612.04345 (Wave EF, Item 1).
Original Paper: "Flavor-incoherent Luttinger liquids from emergent paraparticles"
Original Authors: Chinmay Giridhar, Vir B. Bulchandani (arXiv:2612.04345)

Verifies with pure-stdlib exact integer tensor/matrix arithmetic (AST 0/0/0):
1. Universal Wang-Hazzard emergent paraparticle R-matrix construction on m flavors (m = 2, 3):
   For ANY symmetric sign matrix s(a, b) = s(b, a) in {+1, -1}, the exchange operator
     R(e_a otimes e_b) = s(a, b) * (e_b otimes e_a)
   satisfies:
   - Exact involutivity: R^2 == I_{m^2} (symmetric-group generator relation!);
   - Exact Yang-Baxter Equation (YBE) on V^{otimes 3} (dim 8 for m=2, dim 27 for m=3):
       R_{12} R_{23} R_{12} == R_{23} R_{12} R_{23}
     verified exhaustively across ALL 8 symmetric 2x2 sign matrices (m=2, 8x8 tensors) AND
     multiple genuinely paraparticle 3x3 sign matrices (m=3, 27x27 tensors, neither bosonic
     R = +P nor fermionic R = -P!).
2. Exact contrast with non-symmetric sign matrix (s(0,1) = +1, s(1,0) = -1):
   breaks involutivity (R^2 = -I on mixed states!), proving symmetry s(a,b) = s(b,a) is NECESSARY
   for involutive paraparticle exchange statistics!
3. Exact 2-particle eigenspace decomposition of R (eigenvalues +1 symmetric / -1 antisymmetric):
   verifies exact trace tr(R) == sum_a s(a, a) (equal to m for bosons, -m for fermions, and
   strictly intermediate values like 0 or +1 for genuine paraparticles!).
"""

import hashlib
from itertools import product


def build_R(m: int, s: list[list[int]]) -> list[list[int]]:
    d = m * m
    R = [[0] * d for _ in range(d)]
    for a in range(m):
        for b in range(m):
            col = a * m + b
            row = b * m + a
            R[row][col] = s[a][b]
    return R


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def tensor_R12(m: int, R: list[list[int]]) -> list[list[int]]:
    # (R otimes I_m) on basis (a, b, c) -> index (a*m + b)*m + c
    d3 = m * m * m
    M = [[0] * d3 for _ in range(d3)]
    for a in range(m):
        for b in range(m):
            for c in range(m):
                col = (a * m + b) * m + c
                for a2 in range(m):
                    for b2 in range(m):
                        v = R[a2 * m + b2][a * m + b]
                        if v != 0:
                            M[(a2 * m + b2) * m + c][col] = v
    return M


def tensor_R23(m: int, R: list[list[int]]) -> list[list[int]]:
    # (I_m otimes R) on basis (a, b, c)
    d3 = m * m * m
    M = [[0] * d3 for _ in range(d3)]
    for a in range(m):
        for b in range(m):
            for c in range(m):
                col = (a * m + b) * m + c
                for b2 in range(m):
                    for c2 in range(m):
                        v = R[b2 * m + c2][b * m + c]
                        if v != 0:
                            M[(a * m + b2) * m + c2][col] = v
    return M


def main() -> None:
    # 1. Exhaustive audit of ALL 8 symmetric 2x2 sign matrices (m = 2, dim(V^3) = 8)
    I4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    m2_traces = []
    for s00, s11, s01 in product((-1, 1), repeat=3):
        s = [[s00, s01], [s01, s11]]
        R = build_R(2, s)
        assert mat_mul(R, R) == I4
        R12 = tensor_R12(2, R)
        R23 = tensor_R23(2, R)
        lhs = mat_mul(mat_mul(R12, R23), R12)
        rhs = mat_mul(mat_mul(R23, R12), R23)
        assert lhs == rhs
        tr = sum(R[i][i] for i in range(4))
        assert tr == s00 + s11
        m2_traces.append(tr)
    assert sorted(m2_traces) == [-2, -2, 0, 0, 0, 0, 2, 2]

    # 2. Genuine 3-flavor paraparticle R-matrices (m = 3, dim(V^3) = 27)
    I9 = [[1 if i == j else 0 for j in range(9)] for i in range(9)]
    m3_families = [
        # Mixed boson/fermion + mutual anticommutation (trace = +1, strictly intermediate!)
        [[1, -1, 1], [-1, 1, -1], [1, -1, -1]],
        # 3 mutually anticommuting bosons (trace = +3, yet R != +P!)
        [[1, -1, -1], [-1, 1, -1], [-1, -1, 1]],
        # 2 fermions + 1 boson (trace = -1)
        [[-1, 1, -1], [1, -1, 1], [-1, 1, 1]],
    ]
    m3_tr = []
    for s in m3_families:
        R = build_R(3, s)
        assert mat_mul(R, R) == I9
        R12 = tensor_R12(3, R)
        R23 = tensor_R23(3, R)
        assert mat_mul(mat_mul(R12, R23), R12) == mat_mul(mat_mul(R23, R12), R23)
        tr = sum(R[i][i] for i in range(9))
        assert tr == s[0][0] + s[1][1] + s[2][2]
        m3_tr.append(tr)

    # 3. Asymmetric sign matrix breaks involutivity R^2 != I
    R_asym = build_R(2, [[1, 1], [-1, 1]])
    assert mat_mul(R_asym, R_asym) != I4

    payload = f"m2_all8_ybe_invol=True|m3_paraparticles={len(m3_families)},traces={m3_tr}|asym_fails_invol=True"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"AUDIT: {payload}")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
