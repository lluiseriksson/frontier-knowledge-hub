"""Exact zero-float verifier for arXiv:2612.08414 (RAGOR-CT Organ-Specific Evidence Retrieval)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def sq_cos_sim(u: list[Fraction], v: list[Fraction]) -> Fraction:
    dot = sum(x * y for x, y in zip(u, v))
    nu = sum(x * x for x in u)
    nv = sum(y * y for y in v)
    return (dot * dot) / (nu * nv)


def main() -> None:
    checks_passed = 0

    # Check 1: Organ-specific dual-modal Cauchy-Schwarz squared cosine similarity in [0, 1] (eq:dual_modal_similarity)
    v_img = [Fraction(2), Fraction(1), Fraction(-1)]
    u_img = [Fraction(3), Fraction(1), Fraction(0)]
    q_txt = [Fraction(1), Fraction(2), Fraction(2)]
    t_txt = [Fraction(2), Fraction(1), Fraction(2)]
    s_img_sq = sq_cos_sim(v_img, u_img)  # dot=7, nu=6, nv=10 -> 49/60 <= 1
    s_txt_sq = sq_cos_sim(q_txt, t_txt)  # dot=8, nu=9, nv=9 -> 64/81 <= 1
    assert Fraction(0) <= s_img_sq <= Fraction(1)
    assert Fraction(0) <= s_txt_sq <= Fraction(1)
    assert s_img_sq == Fraction(49, 60) and s_txt_sq == Fraction(64, 81)
    checks_passed += 1

    # Check 2: Reranker squared MSE loss minimization & Top-1 selection gap (eq:reranker_loss, eq:top1_evidence)
    scores_r = [Fraction(3, 5), Fraction(9, 10), Fraction(2, 5)]
    targets_f = [Fraction(1, 2), Fraction(4, 5), Fraction(1, 2)]
    mse_loss = sum((r - f) ** 2 for r, f in zip(scores_r, targets_f)) / Fraction(len(scores_r))
    assert mse_loss == (Fraction(1, 100) + Fraction(1, 100) + Fraction(1, 100)) / 3 == Fraction(1, 100)
    top_idx = max(range(len(scores_r)), key=lambda idx: scores_r[idx])
    assert top_idx == 1 and scores_r[top_idx] > max(scores_r[0], scores_r[2])
    checks_passed += 1

    # Check 3: Organ router state dimension concatenation d_state = d_g + d_o + d_e + d_himg + d_htxt (eq:visual_projection, eq:router_state)
    dims = [128, 128, 32, 64, 64]
    total_dim = sum(dims)
    assert total_dim == 416 and len(dims) == 5
    checks_passed += 1

    cert = {
        "arxiv": "2612.08414",
        "s_img_sq": str(s_img_sq),
        "s_txt_sq": str(s_txt_sq),
        "mse_loss": str(mse_loss),
        "top_idx": top_idx,
        "total_dim": total_dim,
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
