"""Exact zero-float verifier for arXiv:2612.08472 (q-Deformed 1D Ising Hamiltonian)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def q_add(x: Fraction, y: Fraction, q: Fraction) -> Fraction:
    return x + y + (Fraction(1) - q) * x * y


def main() -> None:
    checks_passed = 0

    # Check 1: Periodic 1D Ising Hamiltonian pair-splitting identity sum_i (-J s_i s_{i+1} - h/2 (s_i + s_{i+1})) == H (eq:ising, eq:local)
    j_coup, h_field = Fraction(3, 2), Fraction(1, 2)
    for spins in ([1, 1, -1, 1], [-1, 1, -1, -1], [1, 1, 1, 1]):
        n = len(spins)
        h_global = -j_coup * sum(spins[i] * spins[(i + 1) % n] for i in range(n)) - h_field * sum(spins)
        h_local = sum(
            -j_coup * spins[i] * spins[(i + 1) % n] - (h_field / Fraction(2)) * (spins[i] + spins[(i + 1) % n])
            for i in range(n)
        )
        assert h_global == h_local
    checks_passed += 1

    # Check 2: Tsallis q-addition oplus_q exact associative commutative group law & multiplicative character (eq:qsum)
    # Recall 1 + (1-q)(x oplus_q y) == (1 + (1-q)x) * (1 + (1-q)y) identically!
    q_param = Fraction(3, 4)
    x_val, y_val, z_val = Fraction(2), Fraction(-1), Fraction(3, 2)
    assert q_add(x_val, y_val, q_param) == q_add(y_val, x_val, q_param)
    assert q_add(q_add(x_val, y_val, q_param), z_val, q_param) == q_add(x_val, q_add(y_val, z_val, q_param), q_param)
    assert q_add(x_val, Fraction(0), q_param) == x_val
    lhs_mult = Fraction(1) + (Fraction(1) - q_param) * q_add(x_val, y_val, q_param)
    rhs_mult = (Fraction(1) + (Fraction(1) - q_param) * x_val) * (Fraction(1) + (Fraction(1) - q_param) * y_val)
    assert lhs_mult == rhs_mult == Fraction(9, 8)
    checks_passed += 1

    # Check 3: Rational transfer matrix eigenvalues & trace/determinant identity (eq:ordinaryT, eq:ordinaryeig)
    # At e^{beta J} = 2, e^{-beta J} = 1/2, zero field h = 0 => T = [[2, 1/2], [1/2, 2]]:
    # Eigenvalues Lambda_+ = 5/2, Lambda_- = 3/2, Trace = 4, Det = 15/4!
    t_mat = [[Fraction(2), Fraction(1, 2)], [Fraction(1, 2), Fraction(2)]]
    tr_t = t_mat[0][0] + t_mat[1][1]
    det_t = t_mat[0][0] * t_mat[1][1] - t_mat[0][1] * t_mat[1][0]
    lam_plus, lam_minus = Fraction(5, 2), Fraction(3, 2)
    assert lam_plus + lam_minus == tr_t == Fraction(4)
    assert lam_plus * lam_minus == det_t == Fraction(15, 4)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08472",
        "checks": checks_passed,
        "q_mult": str(lhs_mult),
        "det_t": str(det_t),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
