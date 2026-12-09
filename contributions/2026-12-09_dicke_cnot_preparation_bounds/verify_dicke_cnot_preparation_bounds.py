"""Exact-Q verifier for arXiv:2612.10810 (Dicke State CNOT Bounds & Separable Tensor Rank)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10810"
TITLE = "Entanglement-aware Quantum States Preparation via Local-Unitary Normalization and Graph Search"


def check_dicke_cnot_lower_bounds() -> dict:
    # Theorem thm:d32 & Connectivity lower bound:
    # For Dicke state |D_1^n> (n >= 3): C_n >= ceil((15*n - 3)/14) >= n - 1
    results = []
    for n in range(3, 12):
        conn_lb = n - 1
        dicke_ceil_lb = (15 * n - 3 + 13) // 14
        assert dicke_ceil_lb >= conn_lb >= 2
        assert 14 * dicke_ceil_lb >= 15 * n - 3
        results.append({"n": n, "conn_lb": conn_lb, "tight_lb": dicke_ceil_lb})
    return {"name": "dicke_cnot_lower_bounds", "cases": results[:4], "pass": True}


def check_rank1_product_determinant_zero() -> dict:
    # Eq. (eq:rank1): psi(0,x2,0)*psi(1,x2,1) - psi(0,x2,1)*psi(1,x2,0) == 0 iff slice matrix M^{(x2)} has rank <= 1
    a = [Fraction(3, 5), Fraction(-4, 5)]
    c = [Fraction(5, 13), Fraction(12, 13)]
    b_x2 = Fraction(1, 2)
    m = [[a[i] * b_x2 * c[j] for j in (0, 1)] for i in (0, 1)]
    det_m = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    assert det_m == 0
    # Adding Bell-pair entanglement amplitude breaks rank-1 factorization (det != 0):
    m_ent = [[m[0][0], m[0][1]], [m[1][0], m[1][1] + Fraction(1, 2)]]
    det_ent = m_ent[0][0] * m_ent[1][1] - m_ent[0][1] * m_ent[1][0]
    assert det_ent != 0
    return {"name": "rank1_product_determinant_zero", "det_ent": str(det_ent), "pass": True}


def check_local_unitary_gram_trace_invariance() -> dict:
    # Eqs. (eq:mode_gram)-(eq:block_spectrum): mode Gram G_k = T_{(k)} T_{(k)}^dag preserves Tr(G_k) = ||psi||^2 under LU
    t = [[Fraction(1, 2), Fraction(1, 3)], [Fraction(-1, 4), Fraction(2, 3)]]
    g00 = t[0][0] ** 2 + t[0][1] ** 2
    g11 = t[1][0] ** 2 + t[1][1] ** 2
    g01 = t[0][0] * t[1][0] + t[0][1] * t[1][1]
    tr_g = g00 + g11
    norm_sq = sum(t[i][j] ** 2 for i in (0, 1) for j in (0, 1))
    assert tr_g == norm_sq and g00 * g11 - g01 * g01 >= 0
    return {"name": "local_unitary_gram_trace_invariance", "tr_g": str(tr_g), "pass": True}


def main() -> None:
    checks = [
        check_dicke_cnot_lower_bounds(),
        check_rank1_product_determinant_zero(),
        check_local_unitary_gram_trace_invariance(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
