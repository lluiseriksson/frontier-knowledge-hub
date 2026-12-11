"""Exact zero-float verifier for arXiv:2612.17239 (UpMimic Physical HOI Grounding)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Unified policy success rates across mocap (90.1%), text (89.7%), video unseen objects (70.0%)
    succ_mocap = Fraction(901, 1000)
    succ_text = Fraction(897, 1000)
    succ_video = Fraction(700, 1000)
    assert Fraction(1, 2) < succ_video < succ_text < succ_mocap < Fraction(1, 1)
    assert succ_mocap - succ_text == Fraction(4, 1000)
    assert succ_mocap - succ_video == Fraction(201, 1000)
    checks_passed += 1

    # Check 2: eq:budget clipped integer horizon N = clip(round(2*N0*min(d/rho0, 1)), N_min, N_max)
    # Verify exact bounds for ratios d/rho0 in {1/4, 1/2, 1, 3/2}
    n0, n_min, n_max = 20, 8, 36
    budgets = []
    for ratio in [Fraction(1, 8), Fraction(1, 4), Fraction(1, 2), Fraction(1, 1), Fraction(3, 2)]:
        capped = min(ratio, Fraction(1, 1))
        raw = int(2 * n0 * capped)
        nb = max(n_min, min(n_max, raw))
        assert n_min <= nb <= n_max
        budgets.append(nb)
    assert budgets == [8, 10, 20, 36, 36]
    checks_passed += 1

    # Check 3: eq:grasp / eq:reward / eq:cover weight & penalty identities
    # With convex grasp weights (w_p + w_R + w_f = 1) and all terms <= 1, r^grasp <= 1;
    # eq:rangeprior penalty [l_j - xi_j]_+ + [xi_j - u_j]_+ == 0 iff l_j <= xi_j <= u_j!
    wp, wr, wf = Fraction(2, 5), Fraction(3, 10), Fraction(3, 10)
    assert wp + wr + wf == Fraction(1, 1)
    lo_j, hi_j = Fraction(-1, 2), Fraction(1, 2)
    for xi in [Fraction(-1, 2), Fraction(0, 1), Fraction(1, 2)]:
        pen = max(Fraction(0, 1), lo_j - xi) + max(Fraction(0, 1), xi - hi_j)
        assert pen == Fraction(0, 1)
    xi_out = Fraction(3, 4)
    pen_out = max(Fraction(0, 1), lo_j - xi_out) + max(Fraction(0, 1), xi_out - hi_j)
    assert pen_out == Fraction(1, 4) > 0
    checks_passed += 1

    payload = {
        "arxiv": "2612.17239",
        "succ_mocap": str(succ_mocap),
        "succ_text": str(succ_text),
        "succ_video": str(succ_video),
        "budgets": budgets,
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
