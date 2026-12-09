"""Exact-Q verifier for arXiv:2612.10720 (Boosting spectral filter and Rayleigh oracle)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def boosting_filter(s: Fraction, alpha: Fraction, lam: Fraction, t: int) -> Fraction:
    q = Fraction(1) - (alpha * s) / (s + lam)
    if s == 0:
        return sum((alpha / lam) * (Fraction(1) ** k) for k in range(t))
    return (Fraction(1) - q ** t) / s


def boosting_poly_sum(s: Fraction, alpha: Fraction, lam: Fraction, t: int) -> Fraction:
    q = Fraction(1) - (alpha * s) / (s + lam)
    step = alpha / (s + lam)
    return step * sum(q ** k for k in range(t))


def check_spectral_filter_telescoping() -> dict:
    vals = []
    for alpha in [Fraction(1, 5), Fraction(1, 3)]:
        for lam in [Fraction(1, 2), Fraction(2, 3)]:
            for s in [Fraction(1, 4), Fraction(3, 2), Fraction(4)]:
                for t in [1, 2, 3, 5]:
                    f1 = boosting_filter(s, alpha, lam, t)
                    f2 = boosting_poly_sum(s, alpha, lam, t)
                    assert f1 == f2
                    assert f1 >= 0
                vals.append(str(boosting_filter(s, alpha, lam, 3)))
    return {"checked_filter_values": len(vals)}


def check_monotone_contraction_in_t() -> dict:
    s = Fraction(2)
    alpha = Fraction(1, 2)
    lam = Fraction(1)
    seq = [boosting_filter(s, alpha, lam, t) for t in range(1, 7)]
    assert all(seq[i] < seq[i + 1] for i in range(len(seq) - 1))
    assert all(v < Fraction(1) / s for v in seq)
    return {"seq_last": str(seq[-1]), "limit": str(Fraction(1) / s)}


def check_oracle_cauchy_schwarz_snr() -> dict:
    v_diag = [Fraction(2), Fraction(3), Fraction(5)]
    m_vec = [Fraction(1), Fraction(3, 2), Fraction(2)]
    w_vec = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 4)]
    num = sum(w * m for w, m in zip(w_vec, m_vec))
    var = sum(v * w * w for v, w in zip(v_diag, w_vec))
    oracle_sq = sum((m * m) / v for m, v in zip(m_vec, v_diag))
    assert num * num <= var * oracle_sq
    w_opt = [m / v for m, v in zip(m_vec, v_diag)]
    num_opt = sum(w * m for w, m in zip(w_opt, m_vec))
    var_opt = sum(v * w * w for v, w in zip(v_diag, w_opt))
    assert num_opt * num_opt == var_opt * oracle_sq
    return {"oracle_sq": str(oracle_sq)}


def main() -> None:
    c1 = check_spectral_filter_telescoping()
    c2 = check_monotone_contraction_in_t()
    c3 = check_oracle_cauchy_schwarz_snr()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
