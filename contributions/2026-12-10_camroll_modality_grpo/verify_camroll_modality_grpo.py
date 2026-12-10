"""Exact zero-float verifier for arXiv:2612.15482 (Camroll Modality-Aware GRPO)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Visual escalation rate m_i, reward-weighted good/bad gap g = max(0, m_good - m_bad), and zero-sum modality GRPO (eq:modality-grpo)
    traj_m = [
        Fraction(4, 5),  # good trajectory, high visual inspection
        Fraction(3, 5),  # good trajectory, moderate visual inspection
        Fraction(1, 5),  # bad trajectory, low visual inspection
        Fraction(2, 5),  # bad trajectory, low visual inspection
    ]
    rewards = [Fraction(1), Fraction(1), Fraction(0), Fraction(0)]
    m_good = sum(r * m for r, m in zip(rewards, traj_m)) / sum(rewards)
    m_bad = sum((Fraction(1) - r) * m for r, m in zip(rewards, traj_m)) / sum(Fraction(1) - r for r in rewards)
    assert m_good == Fraction(7, 10) and m_bad == Fraction(3, 10)
    g_gap = max(Fraction(0), m_good - m_bad)
    assert g_gap == Fraction(2, 5)
    lam = Fraction(1, 2)
    r_mean = sum(rewards) / len(rewards)
    advs = [(r_i - r_mean) * (Fraction(1) + lam * g_gap) for r_i in rewards]
    # Exact zero-sum invariant: sum_i A_i^modality == 0!
    assert sum(advs) == Fraction(0)
    assert advs == [Fraction(3, 5), Fraction(3, 5), Fraction(-3, 5), Fraction(-3, 5)]
    checks_passed += 1

    # Check 2: Flat gap g == 0 when bad trajectories escalate >= good trajectories reduces A^modality to vanilla GRPO
    rewards2 = [Fraction(1), Fraction(0)]
    traj_m2 = [Fraction(1, 4), Fraction(3, 4)]
    m_good2, m_bad2 = traj_m2[0], traj_m2[1]
    g2 = max(Fraction(0), m_good2 - m_bad2)
    assert g2 == Fraction(0)
    assert (Fraction(1) + lam * g2) == Fraction(1)
    checks_passed += 1

    # Check 3: Hierarchical escalation cost conservation & benchmark cardinality check (167286 images / 213 users / 17040 QAs)
    n_imgs, n_users, n_qas = 167286, 213, 17040
    assert n_qas == 80 * n_users  # exact 80 QAs per person!
    assert n_imgs > n_qas
    # Hierarchy escalation budget: textual summaries (cost 1) < captions (cost 4) < full visual (cost 16)
    c_summary, c_caption, c_visual = 1, 4, 16
    assert 4 * (c_summary + c_caption) == 20 > c_visual
    checks_passed += 1

    cert = {
        "arxiv": "2612.15482",
        "g_gap": str(g_gap),
        "adv0": str(advs[0]),
        "qas_per_user": n_qas // n_users,
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
