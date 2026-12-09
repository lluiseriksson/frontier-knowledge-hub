"""Exact-Q verifier for arXiv:2612.11029 (DRAFT score adjustment & sampled rank test)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_draft_adjust(
    scores: list[Fraction],
    pi_train: list[Fraction],
    pi_syn: list[Fraction],
    lam: Fraction,
    tau: int,
    cat_size: int,
    sample_hits: list[int],
) -> dict[str, str]:
    assert sum(pi_train) == 1 and sum(pi_syn) == 1 and lam > 0
    assert len(scores) == len(pi_train) == len(pi_syn)
    # Distribution-aware linear ratio surrogate penalty max(0, pi_syn / pi_train - 1) >= 0
    adj = []
    for y, pt, ps in zip(scores, pi_train, pi_syn):
        assert pt > 0
        pen = max(Fraction(0, 1), ps / pt - 1)
        y_tilde = y - lam * pen
        assert y_tilde <= y
        if ps <= pt:
            assert y_tilde == y
        else:
            assert y_tilde < y
        adj.append(y_tilde)
    # Sampled fidelity rank check: |V| * sum(hits) <= tau * L
    L = len(sample_hits)
    assert L > 0 and all(h in (0, 1) for h in sample_hits)
    cnt = sum(sample_hits)
    passed = (cat_size * cnt <= tau * L)
    assert (Fraction(cnt, L) <= Fraction(tau, cat_size)) == passed
    return {
        "n_overgen": str(sum(1 for pt, ps in zip(pi_train, pi_syn) if ps > pt)),
        "adj_sum": str(sum(adj)),
        "p_hat": str(Fraction(cnt, L)),
        "passed": str(passed),
    }


def main() -> None:
    cases = [
        (
            [Fraction(9, 10), Fraction(4, 5), Fraction(3, 5)],
            [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)],
            [Fraction(3, 4), Fraction(1, 8), Fraction(1, 8)],
            Fraction(1, 2),
            10,
            40,
            [0, 0, 1, 0, 0, 0, 1, 0, 0, 0],
        ),
        (
            [Fraction(1, 1), Fraction(2, 3), Fraction(1, 3)],
            [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
            [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
            Fraction(2, 1),
            5,
            25,
            [1, 1, 0, 0, 1],
        ),
        (
            [Fraction(7, 10), Fraction(8, 10), Fraction(2, 5)],
            [Fraction(1, 5), Fraction(2, 5), Fraction(2, 5)],
            [Fraction(2, 5), Fraction(1, 5), Fraction(2, 5)],
            Fraction(1, 4),
            8,
            32,
            [0, 1, 0, 0, 1, 0, 0, 0],
        ),
    ]
    out = [check_draft_adjust(*c) for c in cases]
    assert out[0]["passed"] == "True" and out[0]["n_overgen"] == "1"
    assert out[1]["n_overgen"] == "0" and out[1]["passed"] == "False"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
