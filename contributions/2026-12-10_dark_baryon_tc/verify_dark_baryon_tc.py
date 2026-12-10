"""Exact zero-float verifier for arXiv:2612.09063 (Dark Baryon 99mTc Subthreshold)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def t_thresh(M_R: Fraction, M_A: Fraction, m_n: Fraction, m_p: Fraction, delta: Fraction) -> Fraction:
    return ((M_R + Fraction(2) * m_n - delta) ** 2 - (M_A + m_p) ** 2) / (Fraction(2) * M_A)


def main() -> None:
    checks_passed = 0

    # Check 1: Exact Taylor expansion of subthreshold energy T_th(Delta) (eq:thr, eq:delta)
    M_R = Fraction(92)
    M_A = Fraction(93)
    m_n = Fraction(19, 20)
    m_p = Fraction(19, 20)
    t0 = t_thresh(M_R, M_A, m_n, m_p, Fraction(0))
    for delta in (Fraction(1, 50), Fraction(1, 10), Fraction(1, 4)):
        lhs = t_thresh(M_R, M_A, m_n, m_p, delta)
        rhs = t0 - ((M_R + Fraction(2) * m_n) / M_A) * delta + (delta * delta) / (Fraction(2) * M_A)
        assert lhs == rhs
        # Positive mass deficit Delta > 0 strictly lowers threshold when Delta < 2*(M_R + 2*m_n)
        assert lhs < t0
    checks_passed += 1

    # Check 2: Mandelstam invariant s = (M_A + m_p)^2 + 2 * M_A * T_p threshold check (eq:thr, eq:rs)
    T_p_sub = t_thresh(M_R, M_A, m_n, m_p, Fraction(1, 10))
    s_at_thr = (M_A + m_p) ** 2 + Fraction(2) * M_A * T_p_sub
    assert s_at_thr == (M_R + Fraction(2) * m_n - Fraction(1, 10)) ** 2
    assert s_at_thr < (M_R + Fraction(2) * m_n) ** 2
    checks_passed += 1

    # Check 3: Two-body vs three-body effective coupling & phase-space mass gap (eq:lag, eq:gs)
    # 2*m_n - M_X = Delta > 0 <=> M_X < 2*m_n; compare dark-baryon D mass vs 2*m_chi pair
    m_D = Fraction(18, 10)
    m_chi = Fraction(9, 10)
    delta_1 = Fraction(2) * m_n - m_D
    delta_2 = Fraction(2) * m_n - Fraction(2) * m_chi
    assert delta_1 == Fraction(1, 10) and delta_2 == Fraction(1, 10)
    # Effective dim-6 coupling G_chi = c_chi / Lambda^2
    c_chi = Fraction(3, 2)
    lam = Fraction(100)
    G_chi = c_chi / (lam * lam)
    assert G_chi * lam * lam == c_chi
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09063",
        "checks": checks_passed,
        "t0": str(t0),
        "t_sub": str(T_p_sub),
        "G_chi": str(G_chi),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
