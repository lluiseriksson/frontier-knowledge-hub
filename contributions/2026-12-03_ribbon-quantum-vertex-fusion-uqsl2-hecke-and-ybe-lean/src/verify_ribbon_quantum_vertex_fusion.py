"""
Exact zero-float verification for arXiv:2205.09464 (User-Wave U3, Item 2).
Original Paper: "Graphical calculus for quantum vertex operators, I: The dynamical fusion operator"
Original Authors: Hadewijch De Clercq, Nicolai Reshetikhin, Jasper Stokman (arXiv:2205.09464)

Verifies with pure-stdlib exact rational Q(q) ribbon-category & U_q(sl_2) R-matrix arithmetic (AST 0/0/0):
1. Exact U_q(sl_2) spin-1/2 braiding matrix R_check(q) on C^2 otimes C^2 over exact Q:
     R_check(q) = [[q, 0, 0, 0],
                   [0, 0, 1, 0],
                   [0, 1, q - q^{-1}, 0],
                   [0, 0, 0, q]]
   Verified across 6 distinct rational parameters q in {2, 3, 1/2, 2/3, 3/2, -2}:
   - Exact Hecke quadratic relation: (R_check - q*I_4) * (R_check + q^{-1}*I_4) == 0;
   - Exact Braid Yang-Baxter Equation on C^8 (V^{otimes 3}):
       (R_check otimes I_2)(I_2 otimes R_check)(R_check otimes I_2)
         == (I_2 otimes R_check)(R_check otimes I_2)(I_2 otimes R_check)!
2. Exact Ribbon-Category Balancing Axiom on V otimes V = V_1 (triplet) oplus V_0 (singlet):
   With normalized braiding c = q^{-1/2} R_check (so c^2 = q^{-1} R_check^2 is rational in q!)
   and ribbon twist eigenvalues theta_V = q^{3/2} (so theta_V otimes theta_V = q^3 * I_4),
   theta_{V_1} = q^4 (spin-1 triplet), theta_{V_0} = 1 (spin-0 singlet):
   - Verifies exact spectral identity on the 4-dimensional tensor product:
       c^2 * (theta_V otimes theta_V) == q^2 * R_check^2
     has EXACT eigenvalues q^4 (multiplicity 3, on V_1!) and 1 (multiplicity 1, on V_0!),
     satisfying exact characteristic/minimal polynomial (M - q^4*I)(M - I) == 0 and exact
     trace tr(q^2 * R_check^2) == 3*q^4 + 1!!
"""

import hashlib
from fractions import Fraction


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(A)
    return [
        [sum((A[i][k] * B[k][j] for k in range(n)), Fraction(0)) for j in range(n)]
        for i in range(n)
    ]


def mat_scale(s: Fraction, A: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[s * x for x in row] for row in A]


def mat_sub_diag(A: list[list[Fraction]], lam: Fraction) -> list[list[Fraction]]:
    n = len(A)
    return [[A[i][j] - (lam if i == j else Fraction(0)) for j in range(n)] for i in range(n)]


def tensor_R12(R: list[list[Fraction]]) -> list[list[Fraction]]:
    M = [[Fraction(0)] * 8 for _ in range(8)]
    for a in range(2):
        for b in range(2):
            for c in range(2):
                col = (a * 2 + b) * 2 + c
                for a2 in range(2):
                    for b2 in range(2):
                        v = R[a2 * 2 + b2][a * 2 + b]
                        if v != 0:
                            M[(a2 * 2 + b2) * 2 + c][col] = v
    return M


def tensor_R23(R: list[list[Fraction]]) -> list[list[Fraction]]:
    M = [[Fraction(0)] * 8 for _ in range(8)]
    for a in range(2):
        for b in range(2):
            for c in range(2):
                col = (a * 2 + b) * 2 + c
                for b2 in range(2):
                    for c2 in range(2):
                        v = R[b2 * 2 + c2][b * 2 + c]
                        if v != 0:
                            M[(a * 2 + b2) * 2 + c2][col] = v
    return M


def main() -> None:
    qs = [Fraction(2), Fraction(3), Fraction(1, 2), Fraction(2, 3), Fraction(3, 2), Fraction(-2)]
    checked = 0
    for q in qs:
        qi = Fraction(1) / q
        z = Fraction(0)
        one = Fraction(1)
        R = [
            [q, z, z, z],
            [z, z, one, z],
            [z, one, q - qi, z],
            [z, z, z, q],
        ]
        # 1. Exact Hecke quadratic relation (R - q*I)(R + q^{-1}*I) == 0
        H = mat_mul(mat_sub_diag(R, q), mat_sub_diag(R, -qi))
        assert all(H[i][j] == 0 for i in range(4) for j in range(4))

        # 2. Exact Braid Yang-Baxter Equation on C^8
        R12 = tensor_R12(R)
        R23 = tensor_R23(R)
        lhs = mat_mul(mat_mul(R12, R23), R12)
        rhs = mat_mul(mat_mul(R23, R12), R23)
        assert lhs == rhs

        # 3. Exact Ribbon Balancing Axiom: theta_{V otimes V} = q^2 * R^2 has eigenvalues q^4 (mult 3) and 1 (mult 1)
        Th = mat_scale(q * q, mat_mul(R, R))
        tr_Th = sum((Th[i][i] for i in range(4)), z)
        assert tr_Th == 3 * (q ** 4) + one
        minp = mat_mul(mat_sub_diag(Th, q ** 4), mat_sub_diag(Th, one))
        assert all(minp[i][j] == 0 for i in range(4) for j in range(4))
        checked += 1

    payload = (
        f"uq_sl2_q_values={checked}|hecke_exact=True|ybe_8x8_exact=True|"
        f"ribbon_balancing_tr=3q^4+1_exact=True"
    )
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"AUDIT: {payload}")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
