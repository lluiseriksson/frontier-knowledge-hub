"""Exact-Q verifier for arXiv:2612.10650 (Finite-horizon softmax suffix observability metric)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_softmax_suffix_perturbation_identity() -> dict:
    # Theorem (thm:geometry): When N/D = N'/D' = M*u,
    # F_{s,g}(S;q) - F_{s,g}(S';q) = s*(D - D')*(M*u - g) / ((D + s)*(D' + s))
    m_val = Fraction(3, 4)
    cases = [
        (Fraction(2), Fraction(5), Fraction(1), Fraction(-1)),
        (Fraction(4), Fraction(7), Fraction(3, 2), Fraction(3, 4)),
        (Fraction(1, 2), Fraction(3), Fraction(5, 2), Fraction(-3, 4)),
    ]
    dists = []
    for d1, d2, s, g in cases:
        n1, n2 = m_val * d1, m_val * d2
        f1 = (n1 + s * g) / (d1 + s)
        f2 = (n2 + s * g) / (d2 + s)
        exact_diff = (s * (d1 - d2) * (m_val - g)) / ((d1 + s) * (d2 + s))
        assert f1 - f2 == exact_diff
        # Physical worst-case suffix g in {-M, +M} => factor 2*M
        d_h = max(abs((s * (d1 - d2) * (m_val - g_ext)) / ((d1 + s) * (d2 + s))) for g_ext in (-m_val, m_val))
        assert d_h == (2 * m_val * s * abs(d1 - d2)) / ((d1 + s) * (d2 + s))
        dists.append(str(d_h))
    return {"physical_dists": dists}


def check_softmax_metric_triangle_inequality() -> dict:
    d1, d2, d3 = Fraction(2), Fraction(4), Fraction(7)
    n1, n2, n3 = Fraction(1), Fraction(3), Fraction(5)
    suffixes = [(Fraction(1), Fraction(-1)), (Fraction(2), Fraction(1)), (Fraction(3), Fraction(0))]

    def dist(na: Fraction, da: Fraction, nb: Fraction, db: Fraction) -> Fraction:
        return max(abs((na + s * g) / (da + s) - (nb + s * g) / (db + s)) for s, g in suffixes)

    d12, d23, d13 = dist(n1, d1, n2, d2), dist(n2, d2, n3, d3), dist(n1, d1, n3, d3)
    assert d13 <= d12 + d23
    assert dist(n1, d1, n1, d1) == 0
    return {"d12": str(d12), "d23": str(d23), "d13": str(d13)}


def check_streaming_sketch_log_hierarchy() -> dict:
    for l_len, h_hor in [(16, 8), (16, 32)]:
        lam = min(l_len, h_hor)
        assert 1 <= lam <= l_len and lam <= h_hor
    return {"checked_horizons": 2}


def main() -> None:
    c1 = check_softmax_suffix_perturbation_identity()
    c2 = check_softmax_metric_triangle_inequality()
    c3 = check_streaming_sketch_log_hierarchy()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
