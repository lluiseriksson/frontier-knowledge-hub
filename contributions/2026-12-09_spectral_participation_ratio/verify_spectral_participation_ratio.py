"""Exact-Q verifier for arXiv:2612.10737 (Participation Ratio & Spectral Dimensionality)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10737"
TITLE = "What Does a Model Learn from a Changing World?"


def check_participation_ratio_enclosure() -> dict:
    # Eq. PR = (sum lambda_i)^2 / (sum lambda_i^2) in [1, d] for lambda_i >= 0
    spectra = [
        [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],  # isotropic -> PR = 3
        [Fraction(3, 5), Fraction(3, 10), Fraction(1, 10)],  # anisotropic
        [Fraction(1), Fraction(0), Fraction(0)],             # rank-1 -> PR = 1
    ]
    prs = []
    for lam in spectra:
        d = len(lam)
        s1 = sum(lam)
        s2 = sum(x * x for x in lam)
        pr = (s1 * s1) / s2
        assert Fraction(1) <= pr <= Fraction(d)
        gap = d * s2 - s1 * s1
        pair_sq = sum((lam[i] - lam[j]) ** 2 for i in range(d) for j in range(i + 1, d))
        assert gap == pair_sq >= 0
        prs.append(str(pr))
    assert Fraction(prs[0]) == Fraction(3) and Fraction(prs[2]) == Fraction(1)
    return {"name": "participation_ratio_enclosure", "prs": prs, "pass": True}


def check_participation_ratio_scale_invariance() -> dict:
    # PR(c * lambda) == PR(lambda) for any c != 0
    lam = [Fraction(2, 5), Fraction(1, 3), Fraction(4, 15)]
    c = Fraction(7, 3)
    pr1 = (sum(lam) ** 2) / sum(x * x for x in lam)
    lam_c = [c * x for x in lam]
    pr2 = (sum(lam_c) ** 2) / sum(x * x for x in lam_c)
    assert pr1 == pr2
    return {"name": "participation_ratio_scale_invariance", "pr": str(pr1), "pass": True}


def check_rank_one_collapse_defect() -> dict:
    # (sum lam_i)^2 - sum lam_i^2 = 2 * sum_{i<j} lam_i lam_j >= 0
    lam = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)]
    s1 = sum(lam)
    s2 = sum(x * x for x in lam)
    cross = sum(lam[i] * lam[j] for i in range(3) for j in range(i + 1, 3))
    assert s1 * s1 - s2 == 2 * cross >= 0
    return {"name": "rank_one_collapse_defect", "excess": str(2 * cross), "pass": True}


def main() -> None:
    checks = [
        check_participation_ratio_enclosure(),
        check_participation_ratio_scale_invariance(),
        check_rank_one_collapse_defect(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
