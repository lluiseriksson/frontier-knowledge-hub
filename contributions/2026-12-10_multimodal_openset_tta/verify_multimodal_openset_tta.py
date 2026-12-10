"""Exact zero-float verifier for arXiv:2612.08759 (Multimodal Open-Set Test-Time Adaptation)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Laplace diagonal precision matrix & eps=0.01 damped ridge anchor (eq:laplace_diag, eq:precision_used, eq:anchor_dist)
    n_s = 100
    f_diag = [Fraction(2, 5), Fraction(4, 5), Fraction(6, 5)]
    tau_0 = Fraction(1, 2)
    eps = Fraction(1, 100)
    lam_s = [Fraction(n_s) * f + tau_0 for f in f_diag]
    mean_nsf = Fraction(n_s) * sum(f_diag) / Fraction(len(f_diag))
    lam_used = [ls + eps * mean_nsf for ls in lam_s]
    # Check exact rational entries: mean(100*F) = 80 -> eps * mean = 4/5 -> +0.8 to each entry!
    assert mean_nsf == Fraction(80)
    assert lam_used == [Fraction(413, 10), Fraction(813, 10), Fraction(1213, 10)]
    for val in lam_used:
        assert val > tau_0 > Fraction(0)
    checks_passed += 1

    # Check 2: Quadratic Fisher anchor penalty nonnegativity & strictly positive curvature (eq:anchor_dist, eq:isotropic)
    theta = [Fraction(3, 4), Fraction(-1, 2), Fraction(1)]
    theta_0 = [Fraction(1, 2), Fraction(-1, 2), Fraction(1, 2)]
    diffs = [t - t0 for t, t0 in zip(theta, theta_0)]
    l_anc = sum(l * d * d for l, d in zip(lam_used, diffs))
    # diffs = [1/4, 0, 1/2] -> (1/16)*(413/10) + (1/4)*(1213/10) = 413/160 + 4852/160 = 5265/160 = 1053/32!
    assert l_anc == Fraction(1053, 32) > Fraction(0)
    checks_passed += 1

    # Check 3: Batch MAP objective decomposition L_MAP = (1/|B|) sum (L_UAE + lam_amp L_AMP) + lam_div L_div + L_anc (eq:map_obj)
    b_sz = 2
    l_uae = [Fraction(1, 2), Fraction(3, 4)]
    l_amp = [Fraction(1, 5), Fraction(2, 5)]
    lam_amp, lam_div = Fraction(1, 2), Fraction(1, 4)
    l_div = Fraction(2, 5)
    l_batch = sum(u + lam_amp * a for u, a in zip(l_uae, l_amp)) / Fraction(b_sz) + lam_div * l_div + l_anc
    # Sample avg = ((1/2 + 1/10) + (3/4 + 1/5))/2 = (3/5 + 19/20)/2 = (31/20)/2 = 31/40; + 1/10 + 1053/32 = (124+16+5265)/160 = 5405/160 = 1081/32
    assert l_batch == Fraction(1081, 32) > l_anc
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08759",
        "checks": checks_passed,
        "l_anc": str(l_anc),
        "l_batch": str(l_batch),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
