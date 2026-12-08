#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.11491 (Schrieffer-Wolff Unequal Cavity)."""

from fractions import Fraction
import hashlib


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def comm(A, B):
    AB, BA = matmul(A, B), matmul(B, A)
    return [[AB[i][j] - BA[i][j] for j in range(len(A))] for i in range(len(A))]


def matadd(A, B, ca=Fraction(1), cb=Fraction(1)):
    return [[ca * A[i][j] + cb * B[i][j] for j in range(len(A))] for i in range(len(A))]


def check_schrieffer_wolff_dispersive_cavity():
    checks = 0
    # 4-level single-excitation basis {|1,00>, |0,10>, |0,01>, |0,00>}:
    # H0 = diag(0, delta1, delta2, -omega) in rotating frame around cavity freq
    # V couples cavity mode |1,00> to |0,10> with g1 and to |0,01> with g2 (g1 != g2!)
    for g1, g2 in [(Fraction(1, 5), Fraction(2, 5)), (Fraction(1, 3), Fraction(1, 7))]:
        for d1, d2 in [(Fraction(4), Fraction(6)), (Fraction(5), Fraction(5))]:
            H0 = [
                [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
                [Fraction(0), d1, Fraction(0), Fraction(0)],
                [Fraction(0), Fraction(0), d2, Fraction(0)],
                [Fraction(0), Fraction(0), Fraction(0), Fraction(-3)],
            ]
            V = [
                [Fraction(0), g1, g2, Fraction(0)],
                [g1, Fraction(0), Fraction(0), Fraction(0)],
                [g2, Fraction(0), Fraction(0), Fraction(0)],
                [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
            ]
            # Exact anti-Hermitian generator S solving V + [S, H0] == 0:
            # ([S, H0])_{0,1} = S_{0,1} * d1 = -g1 => S_{0,1} = -g1/d1; S_{1,0} = +g1/d1
            S = [
                [Fraction(0), -g1 / d1, -g2 / d2, Fraction(0)],
                [g1 / d1, Fraction(0), Fraction(0), Fraction(0)],
                [g2 / d2, Fraction(0), Fraction(0), Fraction(0)],
                [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
            ]
            # Verify V + [S, H0] == 0 identically!
            s_h0 = comm(S, H0)
            assert matadd(V, s_h0) == [[Fraction(0)] * 4 for _ in range(4)]
            # Verify [S, V] + 1/2 * [S, [S, H0]] == 1/2 * [S, V] identically!
            sv = comm(S, V)
            s_sh0 = comm(S, s_h0)
            lhs_sw = matadd(sv, s_sh0, Fraction(1), Fraction(1, 2))
            rhs_sw = matadd(sv, sv, Fraction(1, 2), Fraction(0))
            assert lhs_sw == rhs_sw
            # Verify induced effective qubit-qubit flip-flop exchange J_eff = (g1*g2/2)*(1/d1 + 1/d2)
            j_eff_exact = (g1 * g2 / 2) * (Fraction(1, 1) / d1 + Fraction(1, 1) / d2)
            assert rhs_sw[1][2] == rhs_sw[2][1] == j_eff_exact
            # Verify zero-trace invariant of second-order SW Hamiltonian
            assert sum(rhs_sw[i][i] for i in range(4)) == 0
            checks += 4
    return checks


def main():
    total = check_schrieffer_wolff_dispersive_cavity()
    payload = f"2612.11491|total={total}".encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
