"""Exact-Q verifier for arXiv:2612.10965 (reasoning-boundary head normalization & logit suppression)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_boundary_head(head_scores: list[Fraction], attn_weights: list[Fraction], is_boundary: list[bool]) -> dict[str, str]:
    assert len(head_scores) >= 2 and all(s >= 0 for s in head_scores) and sum(head_scores) > 0
    total_s = sum(head_scores)
    probs = [s / total_s for s in head_scores]
    assert sum(probs) == 1 and all(Fraction(0, 1) <= p <= Fraction(1, 1) for p in probs)
    # Boundary suppression preserves normalized non-boundary mass = 1 while setting r_boundary = 0
    assert len(attn_weights) == len(is_boundary) and sum(attn_weights) == 1
    assert all(w >= 0 for w in attn_weights)
    kept_sum = sum(w for w, b in zip(attn_weights, is_boundary) if not b)
    assert kept_sum > 0
    suppressed = [Fraction(0, 1) if b else w / kept_sum for w, b in zip(attn_weights, is_boundary)]
    assert sum(suppressed) == 1
    r_before = sum(w for w, b in zip(attn_weights, is_boundary) if b)
    r_after = sum(w for w, b in zip(suppressed, is_boundary) if b)
    assert r_after == 0 <= r_before
    return {"max_p": str(max(probs)), "r_before": str(r_before), "kept_sum": str(kept_sum)}


def main() -> None:
    cases = [
        ([Fraction(1, 2), Fraction(3, 2), Fraction(2, 1)], [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)], [True, False, False]),
        ([Fraction(0, 1), Fraction(1, 3), Fraction(2, 3)], [Fraction(1, 5), Fraction(2, 5), Fraction(2, 5)], [False, True, False]),
        ([Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)], [Fraction(1, 10), Fraction(3, 10), Fraction(3, 5)], [False, False, True]),
    ]
    out = [check_boundary_head(*c) for c in cases]
    assert out[0]["max_p"] == "1/2" and out[0]["r_before"] == "1/4" and out[0]["kept_sum"] == "3/4"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
