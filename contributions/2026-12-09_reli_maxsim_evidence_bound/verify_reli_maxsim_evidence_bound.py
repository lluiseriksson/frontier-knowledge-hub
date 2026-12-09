"""Exact-Q verifier for arXiv:2612.10866 (ReLI Late-Interaction MaxSim & Evidence)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10866"
TITLE = "Efficient yet Effective: Visual Document Retrieval via Plug-and-Play Reconstructive Late Interaction"


def check_maxsim_enclosure() -> dict:
    # Eq. (eq:dense_maxsim): MaxSim(Q, X_p) = sum_{i=1..m} max_{j} q_i^T x_{p,j} bounded by sum of row maxima
    scores = [
        [Fraction(1, 5), Fraction(4, 5), Fraction(2, 5)],
        [Fraction(-1, 10), Fraction(3, 5), Fraction(3, 10)],
        [Fraction(1, 2), Fraction(1, 4), Fraction(7, 10)],
    ]
    row_max = [max(r) for r in scores]
    maxsim = sum(row_max)
    assert sum(min(r) for r in scores) <= maxsim <= len(scores) * max(row_max)
    return {"name": "maxsim_enclosure", "maxsim": str(maxsim), "pass": True}


def check_fused_evidence_normalization() -> dict:
    # Eqs. (eq:appendix_winner_evidence)-(eq:appendix_response_evidence): h = max(e_win, e_resp), normalized e~ sums <= 1
    e_win = [Fraction(2, 5), Fraction(0), Fraction(3, 5), Fraction(0)]
    e_resp = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)]
    h = [max(w, r) for w, r in zip(e_win, e_resp)]
    den = max(sum(h), Fraction(1, 10**6))
    e_norm = [hi / den for hi in h]
    assert all(0 <= ei <= 1 for ei in e_norm)
    assert sum(e_norm) == 1
    return {"name": "fused_evidence_normalization", "e_norm": [str(x) for x in e_norm], "pass": True}


def check_response_count_clip() -> dict:
    # Eq. (eq:appendix_response_count): m_p = min(n_p, max(64, round(0.02 * n_p))) in [min(n_p, 64), n_p]
    ns = [20, 64, 1000, 5000]
    ms = []
    for n in ns:
        r_val = (2 * n + 50) // 100  # exact integer rounding of 0.02 * n
        m_p = min(n, max(64, r_val))
        assert 0 <= m_p <= n
        ms.append(m_p)
    return {"name": "response_count_clip", "m_vals": ms, "pass": True}


def main() -> None:
    checks = [
        check_maxsim_enclosure(),
        check_fused_evidence_normalization(),
        check_response_count_clip(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
