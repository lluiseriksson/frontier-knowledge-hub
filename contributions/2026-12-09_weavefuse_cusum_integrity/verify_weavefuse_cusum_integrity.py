"""Exact-Q verifier for arXiv:2612.10896 (WeaveFuse Coordinate Fusion & CUSUM Integrity)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10896"
TITLE = "WeaveFuse: Coordinate-Level Knowledge Fusion with Dual-Signal Knowledge-Integrity Screening for One-Shot Federated Learning"


def check_coordinate_convex_fusion() -> dict:
    # Eqs. (eq:fusion)-(eq:softmax): W_hat_j = sum_k A_{k,j} W_j^(k) enclosed in [min W, max W]
    cases = [
        {"alphas": [Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)], "ws": [Fraction(-2, 5), Fraction(1, 5), Fraction(4, 5)]},
        {"alphas": [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)], "ws": [Fraction(0), Fraction(3, 4), Fraction(-1, 4)]},
    ]
    outs = []
    for c in cases:
        assert sum(c["alphas"]) == 1 and all(a >= 0 for a in c["alphas"])
        w_hat = sum(a * w for a, w in zip(c["alphas"], c["ws"]))
        assert min(c["ws"]) <= w_hat <= max(c["ws"])
        outs.append(str(w_hat))
    return {"name": "coordinate_convex_fusion", "fused": outs, "pass": True}


def check_cusum_drift_screening() -> dict:
    # Eq. (eq:cusum): g_t = max(0, d_t - d_{t-1}), S_t = max(0, S_{t-1} + g_t - c) >= 0
    c = Fraction(1, 10)
    deltas = [Fraction(2, 10), Fraction(25, 100), Fraction(22, 100), Fraction(6, 10), Fraction(9, 10)]
    s = Fraction(0)
    hist = []
    for t in range(1, len(deltas)):
        g = max(Fraction(0), deltas[t] - deltas[t - 1])
        s = max(Fraction(0), s + g - c)
        assert g >= 0 and s >= 0
        hist.append((str(g), str(s)))
    assert hist[0][1] == "0" and hist[1][1] == "0" and Fraction(hist[3][1]) > Fraction(hist[2][1]) > 0
    return {"name": "cusum_drift_screening", "history": hist, "pass": True}


def check_adaptive_threshold_floor() -> dict:
    # tau_k = max(alpha * max_t delta_k^(t), tau_min) >= tau_min > 0
    alpha, tau_min = Fraction(3, 2), Fraction(1, 5)
    peaks = [Fraction(1, 10), Fraction(1, 3), Fraction(1, 2)]
    taus = [max(alpha * p, tau_min) for p in peaks]
    for tau, p in zip(taus, peaks):
        assert tau >= tau_min and tau >= alpha * p
    return {"name": "adaptive_threshold_floor", "taus": [str(x) for x in taus], "pass": True}


def main() -> None:
    checks = [
        check_coordinate_convex_fusion(),
        check_cusum_drift_screening(),
        check_adaptive_threshold_floor(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
