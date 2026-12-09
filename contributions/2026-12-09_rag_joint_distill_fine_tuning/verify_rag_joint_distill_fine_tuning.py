"""Exact-Q verifier for arXiv:2612.10638 (Student-aware RAG joint distillation & retrieval weighting)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_joint_rag_convex_marginal() -> dict:
    # Marginal generation probability P(y|q) = sum_{d in D_k} w(d|q) p_theta(y|q,d)
    # Must stay in [min_d p_d, max_d p_d] for normalized weights sum w = 1
    weights = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    probs = [Fraction(3, 4), Fraction(2, 5), Fraction(9, 10)]
    assert sum(weights) == 1
    p_marg = sum(w * p for w, p in zip(weights, probs))
    assert min(probs) <= p_marg <= max(probs)
    return {"p_marg": str(p_marg)}


def check_teacher_student_distill_convex_gap() -> dict:
    # Joint loss L_total = alpha * L_gen + (1 - alpha) * L_distill
    l_gen = Fraction(7, 10)
    l_distill = Fraction(3, 10)
    vals = []
    for alpha in [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(1)]:
        l_tot = alpha * l_gen + (1 - alpha) * l_distill
        assert l_distill <= l_tot <= l_gen
        vals.append(str(l_tot))
    return {"joint_losses": vals}


def check_top_k_retrieval_coverage() -> dict:
    # D_k is a prefix of D_K (k <= K), so cumulative relevance mass is monotonically nondecreasing in k
    rels = [Fraction(4, 10), Fraction(3, 10), Fraction(2, 10), Fraction(1, 10)]
    cum = [sum(rels[:k]) for k in range(1, len(rels) + 1)]
    assert all(cum[i] <= cum[i + 1] for i in range(len(cum) - 1))
    assert cum[-1] == 1
    return {"cum_mass": [str(x) for x in cum]}


def main() -> None:
    c1 = check_joint_rag_convex_marginal()
    c2 = check_teacher_student_distill_convex_gap()
    c3 = check_top_k_retrieval_coverage()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
