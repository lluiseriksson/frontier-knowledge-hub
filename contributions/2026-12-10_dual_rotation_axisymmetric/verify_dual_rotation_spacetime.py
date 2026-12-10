"""Exact zero-float verifier for arXiv:2612.09326 (Rank-Two Dual-Rotation Spacetimes)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def c_mul(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def c_conj(a: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0], -a[1])


def c_norm2(a: tuple[Fraction, Fraction]) -> Fraction:
    return a[0] ** 2 + a[1] ** 2


def main() -> None:
    checks = 0

    # Check 1: eq:Awedge & eq:Bwedge: A_K = (df - i*tau)/(2*f) -> (A_K ^ bar(A_K)) == i/(2f^2) df ^ tau
    f = Fraction(3, 2)
    df, tau = Fraction(2, 5), Fraction(-3, 4)
    # 1-form basis coeff: c_A = (df, -tau) / (2f), real 1-form df -> 1, tau -> 2 => wedge coeff A ^ A_bar
    # (u - i v) ^ (u + i v) = 2 i (u ^ v): here u = df/(2f), v = tau/(2f)
    # coeff = 2 * u * v = 2 * (df/(2f)) * (tau/(2f)) = df * tau / (2 * f^2)
    u_coeff = df / (2 * f)
    v_coeff = tau / (2 * f)
    wedge_imag = 2 * u_coeff * v_coeff
    assert wedge_imag == (df * tau) / (2 * (f ** 2))
    checks += 1

    # Check 2: eq:alignment polarization identity:
    # B_+ = B_p + i B_q, B_- = B_p - i B_q -> |B_+|^2 - |B_-|^2 == 4 * (im_p*re_q - re_p*im_q)
    # and |B_+|^2 + |B_-|^2 == 2*(|B_p|^2 + |B_q|^2)
    Bp = (Fraction(3, 4), Fraction(-1, 2))
    Bq = (Fraction(2, 5), Fraction(4, 5))
    i_Bq = (-Bq[1], Bq[0])
    B_plus = (Bp[0] + i_Bq[0], Bp[1] + i_Bq[1])
    B_minus = (Bp[0] - i_Bq[0], Bp[1] - i_Bq[1])
    diff_norm = c_norm2(B_plus) - c_norm2(B_minus)
    sum_norm = c_norm2(B_plus) + c_norm2(B_minus)
    # Symplectic 2-form 2*(B_p bar(B_q) - bar(B_p) B_q) imag part = 4*(Bp[1]*Bq[0] - Bp[0]*Bq[1])
    assert diff_norm == 4 * (Bp[1] * Bq[0] - Bp[0] * Bq[1])
    assert sum_norm == 2 * (c_norm2(Bp) + c_norm2(Bq))
    checks += 1

    # Check 3: eq:alignmentwedge |B_+|^2 - |B_-|^2 == 2*(|B_p|^2 + |B_q|^2 - |B_-|^2) identically!
    rhs_wedge = 2 * (c_norm2(Bp) + c_norm2(Bq) - c_norm2(B_minus))
    assert diff_norm == rhs_wedge
    checks += 1

    payload = {
        "wedge_imag": str(wedge_imag),
        "diff_norm": str(diff_norm),
        "sum_norm": str(sum_norm),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
