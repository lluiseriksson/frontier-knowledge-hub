"""Zero-float exact rational verification for arXiv:2612.11675 (HIVE Total Covariance)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # Two latent graph states G in {0, 1} with probabilities p_G
    graphs = [
        {
            "p_G": Fraction(2, 5),
            "outcomes": [
                (Fraction(1, 2), Fraction(1), Fraction(2)),
                (Fraction(1, 2), Fraction(3), Fraction(4)),
            ],
        },
        {
            "p_G": Fraction(3, 5),
            "outcomes": [
                (Fraction(1, 3), Fraction(0), Fraction(1)),
                (Fraction(2, 3), Fraction(6), Fraction(7)),
            ],
        },
    ]
    assert sum(g["p_G"] for g in graphs) == 1

    e_fi = Fraction(0)
    e_fj = Fraction(0)
    e_fifj = Fraction(0)
    e_cov_cond = Fraction(0)
    mus = []
    for g in graphs:
        pg = g["p_G"]
        outs = g["outcomes"]
        assert sum(po for po, _, _ in outs) == 1
        mu_i = sum(po * fi for po, fi, _ in outs)
        mu_j = sum(po * fj for po, _, fj in outs)
        cov_g = sum(po * (fi - mu_i) * (fj - mu_j) for po, fi, fj in outs)
        e_cov_cond += pg * cov_g
        mus.append((pg, mu_i, mu_j))
        e_fi += pg * mu_i
        e_fj += pg * mu_j
        e_fifj += pg * sum(po * fi * fj for po, fi, fj in outs)
        assert cov_g == sum(po * fi * fj for po, fi, fj in outs) - mu_i * mu_j
        checks += 1

    total_cov = e_fifj - e_fi * e_fj
    cov_of_means = sum(pg * (mi - e_fi) * (mj - e_fj) for pg, mi, mj in mus)
    assert total_cov == e_cov_cond + cov_of_means
    checks += 1
    certs.append({"total_cov": str(total_cov), "e_cov_cond": str(e_cov_cond), "cov_means": str(cov_of_means)})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
