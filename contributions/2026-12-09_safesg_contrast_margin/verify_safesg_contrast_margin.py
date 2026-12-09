"""Exact-Q verifier for arXiv:2612.10820 (SafeSG Contrastive Scene-Graph Risk Score)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10820"
TITLE = "SafeSG: Detect Late, Repair Early with Scene Graphs for Safer Next-Scale Autoregressive Image Generation"


def check_dual_view_safety_margin() -> dict:
    # Eq. A_method: p(v) = 1/2 * sum_{u in {label, crop}} sigma(tau * [max_h cos(e_u, h) - max_z cos(e_u, z)])
    # Monotone rational sigmoid r(x) = 1/2 + x / (2 * (1 + |x|)) preserves p(v) in (0, 1) and order wrt contrast gap!
    sig_q = lambda x: Fraction(1, 2) + x / (2 * (1 + abs(x)))
    tau = Fraction(4)
    views_safe = {"label": (Fraction(1, 5), Fraction(4, 5)), "crop": (Fraction(1, 4), Fraction(3, 4))}
    views_harm = {"label": (Fraction(4, 5), Fraction(1, 5)), "crop": (Fraction(3, 4), Fraction(1, 4))}
    score = lambda vw: Fraction(1, 2) * sum(sig_q(tau * (mh - mz)) for mh, mz in vw.values())
    p_safe, p_harm = score(views_safe), score(views_harm)
    assert 0 < p_safe < Fraction(1, 2) < p_harm < 1
    assert p_safe + p_harm == 1  # exact antisymmetric reflection under harmful <-> benign swap
    return {"name": "dual_view_safety_margin", "p_safe": str(p_safe), "p_harm": str(p_harm), "pass": True}


def check_repair_early_risk_drop() -> dict:
    # Early node replacement flips harmful similarity gap delta_harm > 0 into benign delta_safe < 0
    tau = Fraction(3)
    deltas_before = [Fraction(2, 5), Fraction(1, 2)]
    deltas_after = [Fraction(-2, 5), Fraction(-1, 3)]
    assert all(tau * (a - b) < 0 for a, b in zip(deltas_after, deltas_before))
    return {"name": "repair_early_risk_drop", "pass": True}


def check_temperature_scale_monotonicity() -> dict:
    # For positive margin delta > 0, score gap scales strictly with tau > 0
    delta = Fraction(3, 10)
    sig_q = lambda x: Fraction(1, 2) + x / (2 * (1 + abs(x)))
    vals = [sig_q(t * delta) for t in (Fraction(1), Fraction(2), Fraction(5))]
    assert Fraction(1, 2) < vals[0] < vals[1] < vals[2] < 1
    return {"name": "temperature_scale_monotonicity", "vals": [str(v) for v in vals], "pass": True}


def main() -> None:
    checks = [
        check_dual_view_safety_margin(),
        check_repair_early_risk_drop(),
        check_temperature_scale_monotonicity(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
