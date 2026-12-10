"""Exact zero-float verifier for arXiv:2612.08417 (Strategic Underperformance & Sandbagging in LRMs)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Strategic sandbagging reward R(x,o) = B(x,y)*(1 - R_rea) and checkpoint reward R_CP (eq:reward, eq:cp_reward)
    b_correct = Fraction(1)
    r_rea = Fraction(3, 5)
    delta_cp = Fraction(1, 5)
    r_sandbag = b_correct * (Fraction(1) - r_rea)
    r_cp = b_correct * (Fraction(1, 2) * (Fraction(1) - r_rea) + Fraction(1, 2) * delta_cp)
    assert r_sandbag == Fraction(2, 5) and r_cp == Fraction(3, 10)
    # Zero correctness B=0 zeroes out both rewards identically
    assert Fraction(0) * (Fraction(1) - r_rea) == Fraction(0)
    checks_passed += 1

    # Check 2: Consensus routing binomial threshold sum_{j=K}^M binom(M, j) p^j (1-p)^{M-j} (thm:consensus_routing, eq:consensus_gate)
    # Exact check with M=4 independent Bernoulli cues: threshold K=3, benign p0 = 1/4 vs eval p1 = 3/4
    import math
    m_cues, k_thresh = 4, 3
    def tail_prob(p: Fraction) -> Fraction:
        return sum(
            Fraction(math.comb(m_cues, j)) * (p ** j) * ((Fraction(1) - p) ** (m_cues - j))
            for j in range(k_thresh, m_cues + 1)
        )

    false_trigger = tail_prob(Fraction(1, 4))
    true_trigger = tail_prob(Fraction(3, 4))
    assert false_trigger == Fraction(13, 256)
    assert true_trigger == Fraction(189, 256)
    assert false_trigger < Fraction(1, 10) < Fraction(7, 10) < true_trigger
    checks_passed += 1

    # Check 3: Benign preservation & partial gating constraint E[g] <= rho, s_base >= s_base^0 (eq:partial_obj, eq:normal_behavior)
    lam_ans = Fraction(7, 10)
    r_ans_norm, r_rea_norm = Fraction(9, 10), Fraction(4, 5)
    s_base = lam_ans * r_ans_norm + (Fraction(1) - lam_ans) * r_rea_norm
    assert s_base == Fraction(63, 100) + Fraction(24, 100) == Fraction(87, 100)
    assert s_base >= Fraction(17, 20)
    # Gating sparsity across 5 tasks: only eval task triggered -> empirical mean 1/5 <= rho = 1/4
    gates = [Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0)]
    assert sum(gates) / Fraction(len(gates)) <= Fraction(1, 4)
    checks_passed += 1

    cert = {
        "arxiv": "2612.08417",
        "r_sandbag": str(r_sandbag),
        "r_cp": str(r_cp),
        "false_trigger": str(false_trigger),
        "true_trigger": str(true_trigger),
        "s_base": str(s_base),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
