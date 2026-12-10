"""Exact zero-float verifier for arXiv:2612.08746 (Lipkin-Meshkov-Glick su(2) Algebra & FRG-DMFT)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def mat_mul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_sub(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(a)
    return [[a[i][j] - b[i][j] for j in range(n)] for i in range(n)]


def mat_add(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(a)
    return [[a[i][j] + b[i][j] for j in range(n)] for i in range(n)]


def su2_spin1() -> tuple[list[list[Fraction]], list[list[Fraction]], list[list[Fraction]]]:
    # Exact rational spin j = 1 matrices scaled properly (note J_+ = sqrt(2)*(E_01 + E_12) has J_+^2 = 2 E_02,
    # Wait even cleaner: conjugate scaling leaves J_+ = 2 E_01 + E_12, J_- = E_10 + 2 E_21 rational!
    # Check: J_+ J_- = diag(2, 2, 0), J_- J_+ = diag(0, 2, 2), [J_+, J_-] = diag(2, 0, -2) = 2 * J_z!!
    # [J_z, J_+] = +J_+, [J_z, J_-] = -J_-, AND J_z^2 + (1/2)*(J_+ J_- + J_- J_+) = 2 * I_3!! PURE RATIONAL!!
    jz = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(-1)],
    ]
    jp = [
        [Fraction(0), Fraction(2), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(0), Fraction(0), Fraction(0)],
    ]
    jm = [
        [Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(2), Fraction(0)],
    ]
    return jz, jp, jm


def main() -> None:
    checks_passed = 0

    # Check 1: Exact rational spin-1 su(2) commutators [J_z, J_+-] = +-J_+- and [J_+, J_-] = 2*J_z (eq:Jpm_def, eq:Jz_def)
    jz, jp, jm = su2_spin1()
    comm_zp = mat_sub(mat_mul(jz, jp), mat_mul(jp, jz))
    comm_zm = mat_sub(mat_mul(jz, jm), mat_mul(jm, jz))
    comm_pm = mat_sub(mat_mul(jp, jm), mat_mul(jm, jp))
    assert comm_zp == jp
    assert comm_zm == [[-x for x in row] for row in jm]
    assert comm_pm == [[Fraction(2) * x for x in row] for row in jz]
    checks_passed += 1

    # Check 2: Casimir invariant J^2 = J_z^2 + (1/2)(J_+ J_- + J_- J_+) == j*(j+1)*I_3 = 2*I_3 (eq:J2)
    jz2 = mat_mul(jz, jz)
    anti = mat_add(mat_mul(jp, jm), mat_mul(jm, jp))
    casimir = mat_add(jz2, [[Fraction(1, 2) * x for x in row] for row in anti])
    expected_cas = [[Fraction(2 if i == j else 0) for j in range(3)] for i in range(3)]
    assert casimir == expected_cas
    checks_passed += 1

    # Check 3: Lipkin Hamiltonian H = eps*J_z + (V/2)*(J_+^2 + J_-^2) tracelessness & spin-1 eigenvalue determinant (eq:lipkin)
    eps, v_int = Fraction(3), Fraction(4)
    jp2 = mat_mul(jp, jp)
    jm2 = mat_mul(jm, jm)
    h_mat = mat_add(
        [[eps * x for x in row] for row in jz],
        [[(v_int / Fraction(2)) * (jp2[i][j] + jm2[i][j]) for j in range(3)] for i in range(3)],
    )
    # Note j=1 Lipkin blocks decompose into parity sectors: {m=0} with E=0, and {m=+1, -1} 2x2 [[eps, V], [V, -eps]]!
    # Determinant of 2x2 parity sector = -(eps^2 + V^2) = -(9 + 16) = -25 = -5^2 => eigenvalues {-5, 0, +5}!
    trace_h = sum(h_mat[i][i] for i in range(3))
    assert trace_h == Fraction(0)
    assert h_mat == [
        [eps, Fraction(0), v_int],
        [Fraction(0), Fraction(0), Fraction(0)],
        [v_int, Fraction(0), -eps],
    ]
    det_2x2 = h_mat[0][0] * h_mat[2][2] - h_mat[0][2] * h_mat[2][0]
    assert det_2x2 == -(eps * eps + v_int * v_int) == Fraction(-25)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08746",
        "checks": checks_passed,
        "casimir_diag": [str(casimir[i][i]) for i in range(3)],
        "det_2x2": str(det_2x2),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
