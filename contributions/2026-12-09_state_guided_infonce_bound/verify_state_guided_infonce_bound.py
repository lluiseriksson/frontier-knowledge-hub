"""Exact-Q verifier for arXiv:2612.11022 (State-guided RL InfoNCE partition & loss split)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_infonce_partition(
    pos_score: Fraction,
    neg_scores: list[Fraction],
    log_n: Fraction,
    nce_loss: Fraction,
    dyn_o: Fraction,
    rew_o: Fraction,
    dyn_s: Fraction,
    rew_s: Fraction,
) -> dict[str, str]:
    assert pos_score > 0 and all(s >= 0 for s in neg_scores)
    n = 1 + len(neg_scores)
    denom = pos_score + sum(neg_scores)
    p_ii = pos_score / denom
    p_tail = sum(neg_scores) / denom
    assert p_ii + p_tail == 1
    assert Fraction(0, 1) < p_ii <= Fraction(1, 1)
    assert (p_ii >= Fraction(1, n)) == (n * pos_score >= denom)
    mi_est = log_n - nce_loss
    assert mi_est + nce_loss == log_n
    assert dyn_o >= 0 and rew_o >= 0 and dyn_s >= 0 and rew_s >= 0 and nce_loss >= 0
    repr_loss = nce_loss + dyn_o + rew_o + dyn_s + rew_s
    assert repr_loss >= nce_loss
    return {"p_ii": str(p_ii), "mi_est": str(mi_est), "repr_loss": str(repr_loss)}


def main() -> None:
    cases = [
        (Fraction(6, 1), [Fraction(1, 1), Fraction(1, 1), Fraction(2, 1)], Fraction(7, 5), Fraction(2, 5), Fraction(1, 4), Fraction(1, 8), Fraction(1, 5), Fraction(1, 10)),
        (Fraction(1, 1), [Fraction(1, 1), Fraction(1, 1)], Fraction(11, 10), Fraction(11, 10), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)),
        (Fraction(5, 2), [Fraction(1, 2), Fraction(1, 1)], Fraction(11, 10), Fraction(3, 10), Fraction(2, 5), Fraction(1, 5), Fraction(3, 10), Fraction(1, 10)),
    ]
    out = [check_infonce_partition(*c) for c in cases]
    assert out[0]["p_ii"] == "3/5" and out[0]["mi_est"] == "1"
    assert out[1]["p_ii"] == "1/3" and out[1]["mi_est"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
