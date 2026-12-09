"""Exact-Q verifier for arXiv:2612.10467 (Reverberation-Mapping Lag Sensitivity & ANOVA)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_anova_sensitivity_sum_sq() -> dict:
    # From eq:continuum_sensitivity: S_C^2 = (1/15) sum_{i=1}^3 sum_{j=1}^5 (tau_{ij} - tau_{.j})^2 >= 0
    tau = [
        [Fraction(10), Fraction(12), Fraction(15), Fraction(9), Fraction(14)],
        [Fraction(11), Fraction(12), Fraction(14), Fraction(10), Fraction(14)],
        [Fraction(9), Fraction(12), Fraction(16), Fraction(11), Fraction(14)],
    ]
    col_means = [Fraction(sum(tau[i][j] for i in range(3)), 3) for j in range(5)]
    sc_sq = Fraction(sum((tau[i][j] - col_means[j]) ** 2 for i in range(3) for j in range(5)), 15)
    assert sc_sq == Fraction(2, 5) >= 0
    # When rows are constant across continuum models, S_C^2 == 0!
    assert sum((tau[i][1] - col_means[1]) ** 2 for i in range(3)) == 0
    return {"S_C_sq": str(sc_sq)}


def check_bayes_evidence_antisymmetry() -> dict:
    # From eq:delta_log_evidence: delta log Z_{ij} = log Z(M_i) - log Z(M_j) satisfies antisymmetry and cocycle!
    z = [Fraction(15, 2), Fraction(6), Fraction(9, 4)]

    def dlog(i: int, j: int) -> Fraction:
        return z[i] - z[j]

    assert dlog(0, 1) + dlog(1, 0) == 0
    assert dlog(0, 1) + dlog(1, 2) == dlog(0, 2) == Fraction(21, 4)
    return {"dlog_02": str(dlog(0, 2))}


def check_gaussian_mixture_skewness_symm() -> dict:
    # From eq:mixture_skewness: symmetric 2-component mixture p1 = p2 = 1/2, m1 = -d, m2 = +d, s1 = s2
    # yields mean M = 0 and third central moment sum p_k ((m_k - M)^3 + 3(m_k - M)s_k^2) == 0 identically!
    d = Fraction(3, 2)
    s2 = Fraction(4, 5)
    p1 = p2 = Fraction(1, 2)
    M = p1 * (-d) + p2 * d
    num = p1 * ((-d - M) ** 3 + 3 * (-d - M) * s2) + p2 * ((d - M) ** 3 + 3 * (d - M) * s2)
    assert M == 0 and num == 0
    return {"skew_num": str(num)}


def main() -> None:
    c1 = check_anova_sensitivity_sum_sq()
    c2 = check_bayes_evidence_antisymmetry()
    c3 = check_gaussian_mixture_skewness_symm()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
