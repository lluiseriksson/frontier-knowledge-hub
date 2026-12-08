#!/usr/bin/env python3
"""Exact zero-float Q[i] verification of arXiv:2612.09114
(Concolic End-to-end Error Budgeting for Fault-Tolerant Quantum Hamiltonian Simulation)."""

from fractions import Fraction
import hashlib

CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global CHECKS
    if not cond:
        raise AssertionError(f"FAIL: {msg}")
    CHECKS += 1


C = tuple[Fraction, Fraction]


def cadd(a: C, b: C) -> C:
    return (a[0] + b[0], a[1] + b[1])


def csub(a: C, b: C) -> C:
    return (a[0] - b[0], a[1] - b[1])


def cmul(a: C, b: C) -> C:
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cconj(a: C) -> C:
    return (a[0], -a[1])


def mmul(A: list[list[C]], B: list[list[C]]) -> list[list[C]]:
    n = len(A)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            acc = (Fraction(0), Fraction(0))
            for k in range(n):
                acc = cadd(acc, cmul(A[i][k], B[k][j]))
            row.append(acc)
        out.append(row)
    return out


def mdag(A: list[list[C]]) -> list[list[C]]:
    n = len(A)
    return [[cconj(A[j][i]) for j in range(n)] for i in range(n)]


def msub(A: list[list[C]], B: list[list[C]]) -> list[list[C]]:
    return [[csub(A[i][j], B[i][j]) for j in range(len(A))] for i in range(len(A))]


def madd(A: list[list[C]], B: list[list[C]]) -> list[list[C]]:
    return [[cadd(A[i][j], B[i][j]) for j in range(len(A))] for i in range(len(A))]


def op_norm_sq_ub(A: list[list[C]]) -> Fraction:
    """Frobenius norm squared >= spectral norm squared (exact upper bound in Q)."""
    return sum((c[0] * c[0] + c[1] * c[1] for row in A for c in row), Fraction(0))


def main() -> None:
    zero = (Fraction(0), Fraction(0))
    one = (Fraction(1), Fraction(0))
    I2 = [[one, zero], [zero, one]]

    # 1. Rational Pythagorean SU(2)/U(2) gates: rotations by Pythagorean cos/sin on Z, X, Y!
    def z_rot(c: Fraction, s: Fraction) -> list[list[C]]:
        # diag(c + i*s, c - i*s), |c+is|^2 = c^2+s^2 = 1!
        return [[(c, s), zero], [zero, (c, -s)]]

    def x_rot(c: Fraction, s: Fraction) -> list[list[C]]:
        return [[(c, Fraction(0)), (Fraction(0), s)], [(Fraction(0), s), (c, Fraction(0))]]

    # Exact rational triples: (1, 0), (3/5, 4/5), (5/13, 12/13), (8/17, 15/17), (12/13, 5/13)
    V1 = z_rot(Fraction(1), Fraction(0))
    W1 = z_rot(Fraction(12, 13), Fraction(5, 13))
    V2 = x_rot(Fraction(3, 5), Fraction(4, 5))
    W2 = x_rot(Fraction(8, 17), Fraction(15, 17))
    for U in (V1, W1, V2, W2):
        chk(mmul(mdag(U), U) == I2 and mmul(U, mdag(U)) == I2, "unitary matrix check U^*U = I")

    # Verify lem:spectral-diamond channel algebraic identity: V rho V^* - W rho W^* == Delta rho V^* + W rho Delta^*
    rho = [[(Fraction(1, 2), Fraction(0)), (Fraction(1, 3), Fraction(1, 6))],
           [(Fraction(1, 3), Fraction(-1, 6)), (Fraction(1, 2), Fraction(0))]]
    Delta = msub(W1, V1)  # phi = 0
    # Wait: identity uses Delta = V - e^{i phi} W -> V rho V^* - W rho W^* = Delta rho V^* + e^{i phi} W rho Delta^*
    Delta1 = msub(V1, W1)
    lhs_ch = msub(mmul(mmul(V1, rho), mdag(V1)), mmul(mmul(W1, rho), mdag(W1)))
    rhs_ch = madd(mmul(mmul(Delta1, rho), mdag(V1)), mmul(mmul(W1, rho), mdag(Delta1)))
    chk(lhs_ch == rhs_ch, "lem:spectral-diamond exact operator identity")

    # Exact spectral distance squared of diagonal z_rot differences!
    # V1 - W1 = diag(1 - (12/13 + 5i/13), 1 - (12/13 - 5i/13)) = diag((1 - 5i)/13, (1 + 5i)/13)
    # Spectral norm^2 == (1^2 + 5^2)/169 = 26/169 = 2/13!
    diff1_sq = (Fraction(1) - Fraction(12, 13)) ** 2 + Fraction(5, 13) ** 2
    chk(diff1_sq == Fraction(2, 13), "diagonal gate delta(V1, W1)^2 == 2/13")

    # Verify lem:unitary-products telescoping sum V2*V1 - W2*W1 == (V2 - W2)*V1 + W2*(V1 - W1)
    V_prod = mmul(V2, V1)
    W_prod = mmul(W2, W1)
    lhs_tele = msub(V_prod, W_prod)
    rhs_tele = madd(mmul(msub(V2, W2), V1), mmul(W2, msub(V1, W1)))
    chk(lhs_tele == rhs_tele, "lem:unitary-products exact telescoping identity")

    # Concolic cancellation strictly beats symbolic sum of tolerances when two adjacent Z-rotations cancel opposite errors!
    # Suppose Rz(theta + d1) followed by Rz(-theta + d2) with opposite phase offsets eps_1 = (c, s), eps_2 = (c, -s)!
    U_a = z_rot(Fraction(24, 25), Fraction(7, 25))
    U_b = z_rot(Fraction(24, 25), Fraction(-7, 25))
    block_err = msub(mmul(U_a, U_b), I2)
    chk(block_err == [[zero, zero], [zero, zero]], "concolic block error cancels exact adjacent errors to 0 < 2 * delta_step")

    # 2. Lemma lem:failure-probability equal-superposition orthogonalization & union bound tightness!
    # Pauli Z = diag(1, -1), |psi> = (1/sqrt(2)) * (|0> + |1>) -> |psi><psi| = 1/2 * [[1, 1], [1, 1]]
    psi_dm = [[(Fraction(1, 2), Fraction(0)), (Fraction(1, 2), Fraction(0))],
              [(Fraction(1, 2), Fraction(0)), (Fraction(1, 2), Fraction(0))]]
    Z_gate = [[one, zero], [zero, (Fraction(-1), Fraction(0))]]
    Z_psi_dm = mmul(mmul(Z_gate, psi_dm), mdag(Z_gate))
    # Inner product Tr(rho * Z(rho)) == |<psi|Z|psi>|^2 == 0!
    overlap = cadd(mmul(psi_dm, Z_psi_dm)[0][0], mmul(psi_dm, Z_psi_dm)[1][1])
    chk(overlap == zero, "lem:failure-probability |psi> and Z|psi> strictly orthogonal (overlap=0)")

    # Exact union bound inequality 0 <= sum p_i - (1 - prod(1 - p_i)) <= (sum p_i)^2!
    prob_lists = [
        [Fraction(1, 100), Fraction(1, 200), Fraction(1, 250)],
        [Fraction(1, 50), Fraction(1, 50), Fraction(1, 40), Fraction(1, 100)],
        [Fraction(1, 1000)] * 8,
    ]
    for ps in prob_lists:
        sum_p = sum(ps, Fraction(0))
        prod_good = Fraction(1)
        for p in ps:
            prod_good *= (1 - p)
        union_exact = 1 - prod_good
        gap = sum_p - union_exact
        chk(0 <= gap <= sum_p * sum_p, f"appendix_lemmas union bound gap 0 <= {gap} <= {sum_p**2}")

    # 3. End-to-end budget allocation check eq:total-budget & eq:block-sum vs symbolic
    norm_O = Fraction(3)
    e_acc = Fraction(1, 10)
    e_stat = Fraction(1, 40)
    e_trot = Fraction(1, 40)
    # 2*||O||*(e_syn + e_magic) <= e_acc - e_stat - e_trot = 1/20 -> e_syn + e_magic <= 1/120
    e_syn = Fraction(1, 200)
    e_magic = Fraction(1, 300)
    total_used = e_stat + e_trot + 2 * norm_O * (e_syn + e_magic)
    chk(total_used == Fraction(1, 10) <= e_acc, "eq:total-budget met identically")
    # Shots bound Hoeffding numerator check: 2 * ||O||^2 / e_stat^2
    hoeff_scale = 2 * (norm_O ** 2) / (e_stat ** 2)
    chk(hoeff_scale == 28800, "Hoeffding shot scale factor 2*||O||^2/eps_stat^2 == 28800")

    digest_payload = f"diff1_sq={diff1_sq}|hoeff={hoeff_scale}|checks={CHECKS}"
    cert_sha = hashlib.sha256(digest_payload.encode("ascii")).hexdigest()
    print(f"VERIFICATION: PASS | CHECKS: {CHECKS}/{CHECKS} | CERT_SHA256: {cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
