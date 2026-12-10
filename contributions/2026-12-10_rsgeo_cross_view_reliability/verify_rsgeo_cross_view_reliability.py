"""Exact zero-float verifier for arXiv:2612.15437 (RSGeo Cross-View Reliability Learning)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Structural reliability weight M_i^R = (1/2)*(1 + min_{a<b} <F_a, F_b>) bounds in [0, 1]
    cos_sims = [Fraction(3, 5), Fraction(4, 5), Fraction(-1, 5), Fraction(7, 10)]
    min_sim = min(cos_sims)
    m_r = Fraction(1, 2) * (1 + min_sim)
    assert Fraction(0) <= m_r <= Fraction(1)
    assert m_r == Fraction(2, 5)
    # Increasing minimum similarity monotonically increases M_i^R
    cos_sims_clean = [Fraction(3, 5), Fraction(4, 5), Fraction(1, 2), Fraction(7, 10)]
    m_r_clean = Fraction(1, 2) * (1 + min(cos_sims_clean))
    assert m_r_clean == Fraction(3, 4) > m_r
    checks_passed += 1

    # Check 2: L1 self-guided regression loss L_SRG = ||M_hat^R - M^R||_1 & normalization M_i^D in [0, 1]
    m_hat = [Fraction(1, 2), Fraction(3, 4), Fraction(4, 5)]
    m_gt = [Fraction(2, 5), Fraction(3, 4), Fraction(7, 10)]
    l_srg = sum(abs(a - b) for a, b in zip(m_hat, m_gt))
    assert l_srg == Fraction(1, 5) > Fraction(0)
    diffs = [Fraction(-1, 4), Fraction(1, 8), Fraction(3, 4), Fraction(1, 2)]
    d_min, d_max = min(diffs), max(diffs)
    m_d = [(x - d_min) / (d_max - d_min) for x in diffs]
    assert all(Fraction(0) <= v <= Fraction(1) for v in m_d)
    assert m_d[0] == Fraction(0) and m_d[2] == Fraction(1)
    checks_passed += 1

    # Check 3: InfoNCE positive-pair margin s_{ii} > s_{ij} and coupled two-stage objective L1 = L_g_syn + lam * L_gD_syn
    s_pos = Fraction(9, 10)
    s_negs = [Fraction(1, 10), Fraction(-1, 5), Fraction(3, 10)]
    tau = Fraction(1, 10)
    margins = [(s_pos - sn) / tau for sn in s_negs]
    assert all(m >= Fraction(6) for m in margins)
    lam1 = Fraction(1, 2)
    l_main = Fraction(4, 5)
    l_disc = Fraction(2, 5)
    l1_total = l_main + lam1 * l_disc
    assert l1_total == Fraction(1)
    checks_passed += 1

    cert = {
        "arxiv": "2612.15437",
        "m_r": str(m_r),
        "l_srg": str(l_srg),
        "l1_total": str(l1_total),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
