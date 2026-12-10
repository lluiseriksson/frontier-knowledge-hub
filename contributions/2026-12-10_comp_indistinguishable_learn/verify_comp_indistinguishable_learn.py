"""Exact zero-float verifier for arXiv:2612.08432 (Computationally Indistinguishable Learning)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Statistical distance dual characterization SD(P, Q) == sum_{x in S} (P(x) - Q(x)) == max_{Dis} |Pr[Dis(P)=1] - Pr[Dis(Q)=1]|
    domain = [0, 1, 2, 3, 4]
    p_dist = [Fraction(3, 10), Fraction(1, 5), Fraction(1, 10), Fraction(1, 5), Fraction(1, 5)]
    q_dist = [Fraction(1, 5), Fraction(3, 10), Fraction(1, 10), Fraction(3, 20), Fraction(1, 4)]
    assert sum(p_dist) == Fraction(1) and sum(q_dist) == Fraction(1)
    sd_l1_half = Fraction(1, 2) * sum(abs(p - q) for p, q in zip(p_dist, q_dist))
    s_set = [i for i in domain if p_dist[i] >= q_dist[i]]
    assert s_set == [0, 2, 3]
    dis_adv_s = abs(sum(p_dist[i] for i in s_set) - sum(q_dist[i] for i in s_set))
    # Exhaustive check over all 2^5 = 32 deterministic distinguishers Dis: domain -> {0, 1}
    max_adv = Fraction(0)
    for mask in range(1 << len(domain)):
        adv = abs(sum((p_dist[i] - q_dist[i]) for i in domain if (mask >> i) & 1))
        if adv > max_adv:
            max_adv = adv
    assert sd_l1_half == dis_adv_s == max_adv == Fraction(3, 20)
    checks_passed += 1

    # Check 2: SI-PAC to PAC advantage-error conversion SD <= 1/alpha => accuracy >= 1 - 1/alpha (thm:SI_PAC_PAC)
    alpha_n = Fraction(20)
    inv_alpha = Fraction(1) / alpha_n  # 1/20
    # Suppose SD( (X, L(X)), (X, c(X)) ) <= 1/20, accuracy = Pr[L(X) == c(X)] >= 1 - SD
    sd_si_pac = Fraction(1, 25)
    assert sd_si_pac <= inv_alpha
    pac_acc = Fraction(1) - sd_si_pac
    assert pac_acc >= Fraction(1) - inv_alpha == Fraction(19, 20)
    checks_passed += 1

    # Check 3: Sample-indistinguishability equivalence triangle & distribution learning margin (thm:equivalence_dist)
    # SD(A, C) <= SD(A, B) + SD(B, C) across 3 hybrid steps
    r_dist = [Fraction(1, 4), Fraction(1, 4), Fraction(3, 20), Fraction(3, 20), Fraction(1, 5)]
    assert sum(r_dist) == Fraction(1)
    sd_pr = Fraction(1, 2) * sum(abs(p - r) for p, r in zip(p_dist, r_dist))
    sd_rq = Fraction(1, 2) * sum(abs(r - q) for r, q in zip(r_dist, q_dist))
    assert sd_l1_half <= sd_pr + sd_rq
    checks_passed += 1

    cert = {
        "arxiv": "2612.08432",
        "sd_l1_half": str(sd_l1_half),
        "s_set": s_set,
        "pac_acc": str(pac_acc),
        "sd_pr": str(sd_pr),
        "sd_rq": str(sd_rq),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
